---
title: "Multi-cluster is where you start, not where you end up"
url: "https://www.together.ai/blog/multi-cluster-fine-tuning"
fetched_at: 2026-12-20T10:00:50.139165+00:00
source: "Together AI Blog"
tags: [blog, raw]
---

# Multi-cluster is where you start, not where you end up

Source: https://www.together.ai/blog/multi-cluster-fine-tuning

Inside a data center, nodes are wired together with InfiniBand, which is what our multi-node training relies on. Between data centers there is no such link. A job that needs sixteen nodes talking to each other at full speed has to find all sixteen in one building. It cannot borrow four from down the road.
Capacity is real, and there is plenty of it. What it is not is interchangeable. It is a set of clusters, in different data centers, often with different providers, and a job lives inside exactly one of them.
People tend to discover the consequence late. Any user-facing service built on top of that hardware —
fine-tuning
, custom training, an inference API — is multi-cluster whether it wanted to be or not. There is no configuration in which it is running in a single cluster, and no amount of growth that makes that true.
The other half of the problem is that GPUs are the most expensive thing in the building. A node you are holding but not using is not merely idle. It is a node that could be running another team's workload, or be sold as spot capacity. The target is not "have enough GPUs". It is "hold what you are using, and give the rest back quickly enough for it to matter to someone".
Jobs pile up, the dedicated cluster fills, GPUs are attached where the queue is, the backlog drains into them, and the capacity goes back once the work is done.
A dataplane you can drop anywhere
If a service has to span clusters, the thing that runs on a cluster has to be portable. For us that is the fine-tuning dataplane: a Flyte data plane, Volcano for gang scheduling, the Kubeflow training operator, a pod template, an agent that reports what the cluster has free, a model-cache reconciler, a cleanup daemon. The control plane — API, job processor, Flyte admin, database, object storage — lives somewhere else entirely and talks to all of them.
One dataplane. Everything in the lower box has to be installed, registered and warm before a single job can run.
The first cluster we set up by hand. That is fine for one. It stops being fine at two, because the second cluster is never quite the same shape as the first, and the differences end up living in somebody's head instead of in a file.
So onboarding became one entry in a registry:
- name: <cluster-name>
  clusterType: gpu
  infraType: ic
  storageClass: wekafs
  components:
    flyte-data-plane: true
    training-operator: true
    volcano: true
    hf-model-cache-reconciler: true
  additionalLabels:
    fine-tuning: "true"
    gpu-type: h100
That renders into an ArgoCD cluster secret carrying one label per enabled component. Each component is its own ApplicationSet, installing itself on whichever clusters opted in. Around thirty are wired this way. Turning one on is flipping a boolean; turning it off removes the app rather than leaving an orphan behind.
The workload chart layers its values so a cluster only states what actually differs:
values.yaml                 # chart defaults
+ values-prod.yaml          # environment
+ values-<cluster>.yaml     # only the deltas
The deltas are mostly pod-template shapes — CPU, memory, GPU and RDMA requests follow node topology — plus node affinity.
The part that matters most is which way the information flows. Each cluster runs an agent that reports what it has, and nobody maintains a list of clusters in the control plane by hand. The registry is the only place a cluster is declared, and the control plane's cluster configuration is generated from it. Adding a cluster is one registry entry and a sync, and it does not need a code change or a release of the service. If it did, every new cluster would mean a config change and a release on the busiest service we run, and in practice the fleet would quietly stop growing at whatever number made that annoying.
Two ways to get bigger
Once a dataplane is cheap to install, there are two ways to grow.
The first is to put more workloads into the same cluster — fine-tuning, RL and inference as tenants of one big cluster. Hardware gets used well. In exchange you manage interference forever. Tenants share the network fabric, the filesystem and the scheduler queue. Different teams may build and run those services, so quota questions come up, and so does the question of what to do with capacity that sits idle. It can be done, but sharing a cluster always adds friction between tenants.
The second is to give each workload its own cluster, and run several clusters inside the same data center. Interference stops being something you manage and becomes something that cannot happen. Each cluster can also be shaped for its job — GPU type, interconnect, storage, region — instead of being a compromise between three workloads with different needs.
The bill for the second option is that you now have a lot of clusters, and each one needs the whole stack installed, registered, monitored and upgraded. That is only affordable if standing up a dataplane costs almost nothing, which is the previous section. The two choices are linked: cluster-per-workload is a good idea exactly when a cluster is cheap to create.
It also needs machinery that most infrastructure does not have — creating clusters on demand, across regions, and resizing them while they are running. That is the part
Together GPU Clusters
does for us. A team gets its own cluster rather than a queue position in somebody else's.
Then GPUs became the part that moves
A cluster is stateful, which is why being able to resize one matters more than it sounds. Tearing a cluster down to give GPUs back also throws away the operators, the cached weights, the container layers, the registration and the storage wiring — everything in the diagram above. Resizing keeps all of that warm and leaves the GPUs as the only part that comes and goes.
The signal to scale comes from the queue, not from utilization. A busy GPU tells you nothing about whether you need more of them; a job that could not be placed tells you exactly how many nodes are missing. So demand is measured as unplaced work, and idle headroom defaults to zero.
Ten minutes of queue against a job that runs for hours
The animation above compresses roughly ten minutes of real time. A job arrives with nowhere to run; the queue depth becomes demand; nodes are requested from the provider and join the cluster; the image and weights caches mark them usable; the scheduler places the job.
For fine-tuning, that barely registers. A typical run is four hours to a couple of days, so provisioning costs a few percent of wall-clock at most — and it is paid once rather than per job, because everything queued behind the first one lands on nodes that are already warm.
This is also the part that does not generalize. It works because the jobs are long and nobody is waiting on any single one of them in real time. Serving traffic would find a ten-minute cold start unacceptable and would have to keep capacity warm instead. Scale-to-zero is a property of the workload before it is a property of the infrastructure.
Conclusion
Almost none of this was training code. The shape of the hardware — fast inside a data center, absent between them — makes multi-cluster the starting condition rather than a stage you reach later. Once that is true, the useful move is to make a dataplane something you can drop onto a cluster with one config entry, because that is what makes it affordable to give each workload its own cluster instead of a share of someone else's. Everything after that is bookkeeping: knowing what capacity exists, what is already spoken for, and how long a node takes to become genuinely usable.
