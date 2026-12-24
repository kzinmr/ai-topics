---
title: "How Inductive runs fast, isolated FEP simulations at scale on Modal"
url: "https://modal.com/customers/inductive-fep-simulations-modal"
fetched_at: 2026-12-24T10:01:10.252599+00:00
source: "Modal Blog"
tags: [blog, raw]
---

# How Inductive runs fast, isolated FEP simulations at scale on Modal

Source: https://modal.com/customers/inductive-fep-simulations-modal

Inductive
is a chemical intelligence organization accelerating biopharma drug discovery by combining advanced AI models, expert chemists, and integrated virtual and physical lab capabilities. At the center of its platform are
Compass
, a molecular design environment where medicinal chemists can get live ML predictions for properties like solubility and metabolic stability, and
Indy
, an AI chemistry assistant that can process and analyze assay data, design new compounds, and access physics-based simulation tools.
During lead optimization (the process of iteratively improving a compound to develop a clinical candidate) chemists need high-accuracy predictions of how well designs bind to the protein target, a metric known as
binding affinity
, to decide which compounds are worth synthesizing. Free-energy perturbation (FEP) provides that rigor through physics-based molecular dynamics simulations, but translating FEP into scalable software presents several challenges: long iteration times, heavy GPU orchestration, and complex multi-tenant security requirements for sensitive user data.
By building their FEP offering on Modal, Inductive turned FEP into an on-demand workflow that finishes in
one to three hours from cold start
instead of overnight, scales across
hundreds of GPUs
, and enforces strict per-customer isolation with zero customer data retained. The platform allows chemists at partner companies to iterate rapidly with Inductive's
embedded experts
and Indy to develop and validate FEP protocols, predict binding affinity for weekly compound designs, and analyze results.
“The FEP results we have received from our partnership with Inductive have become an integral part of our decision making in each design cycle as we balance potency with ADME and PK properties.”
Patrick Lee
CSO partner team at Curie.Bio
Bursty, compute-heavy, and IP-sensitive FEP workloads
FEP simulations estimate relative binding free energies across a network of candidate molecules, known as a ligand transformation map. Each transformation map fans out into dozens or
100s of independent simulation jobs
—three legs per edge covering the
complex
(protein-bound),
solvent
, and
vacuum
states.
Delivering FEP as a software product creates several infrastructure challenges:
Spiky, parallel compute demand:
Usage fluctuates sharply as chemists launch full transformation maps on demand.
Heterogeneous GPU requirements:
Different simulation legs and protein targets have different compute profiles, requiring multiple GPU types to optimize cost and performance.
Strict IP and data isolation:
Biotech customers work on proprietary, high-value drug programs. Tenant isolation, ephemeral compute, and tight data controls are imperative.
Isolated, zero-persistence FEP on Modal
Inductive Bio built their FEP offering using
TMD
, a high-performance molecular dynamics engine, and designed it around Modal for elastic GPU scale-up.
Rather than running a shared multi-tenant cluster, Inductive gives every customer a dedicated, 1:1 isolated stack: their own deployment of the FEP web app, paired with a dedicated
restricted Modal environment
.
Every simulation leg executes a four-step flow:
Dispatch:
A customer’s web app or Indy instance builds the ligand map and queues each leg through an authenticated endpoint in that customer’s matching Modal environment.
Auth:
Inside Modal, each container exchanges its Modal-signed OIDC token for short-lived AWS credentials. AWS issues those credentials to that customer’s environment, scoped strictly to the customer’s S3 bucket.
Read and write directly:
Structures and simulation outputs stream directly between the container and S3 over TLS.
Discard:
Every simulation leg runs inside its own ephemeral container, which is torn down as soon as the leg completes.
Right-sized, elastic GPU scaling
Because Modal allocates GPUs at runtime, Inductive Bio can match hardware to each leg and target rather than forcing every job onto a single instance type. Complex legs and larger proteins run on
NVIDIA L40S GPUs
, while solvent legs, vacuum legs, and smaller proteins run on
NVIDIA L4 GPUs
—users can also select hardware tiers directly to balance turnaround time against credit spend.
Each customer environment scales elastically up to
50 concurrent GPUs
per run, allowing chemists to parallelize FEP jobs while Modal scales through bursty, unpredictable workloads.
“Working with Modal has helped us launch a great FEP platform. Their compute scales near-instantly, they provide the security features we need for sensitive workloads, and their great dev experience has made it easy for us to add features and iterate quickly.”
Alex Rich
Head of Machine Learning
Speed as a product differentiator
Even running entirely from cold start, a full FEP transformation map completes in roughly
one to three hours
. Compared to traditional FEP workflows that can stall medicinal chemistry cycles with overnight runs, that turnaround makes physics-based binding prediction practical inside day-to-day lead optimization.
On the well-known FEP benchmark set for the protein BACE, the 62-edge map runs in just 42 minutes in Inductive FEP. This is over an order of magnitude faster than OpenFE on identical hardware, while achieving equal compound ranking performance. Compared to a single 8-GPU node, the improvement is even greater.
“The speed and scalability we get from Modal lets us optimize per-customer FEP protocols to a degree not previously possible. This continuous refinement ensures high quality binding affinity predictions as our customers’ chemical matter evolves.”
Gaby Gerlach
Computational Chemist at Inductive
Expanding Modal across R&D
With FEP running in production on Modal, Inductive is expanding its use of the platform beyond physics-based simulations into core ML research and development. Inductive is using Modal for a variety of large-scale training jobs, including:
Molecular foundation models that capture the properties of small molecules
Co-folding affinity models that provide rapid binding predictions to complement FEP
Vision models that extract toxicity signals from cell-painting image data
By pairing on-demand GPU scale with per-customer isolation and zero-persistence execution, Inductive gives biotech teams the speed of serverless compute without compromising the security their drug discovery programs require.
