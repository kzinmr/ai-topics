---
title: "Reconstructing molecular structures with AI"
url: https://openai.com/index/reconstructing-molecular-structures-with-ai
fetched_at: 2026-12-11T10:02:50Z
source: OpenAI News
tags: [blog, raw]
---

December 10, 2026

 Research Publication Reconstructing molecular structures with AI Benchmark suggests GPT‑6.2 Astra can reconstruct molecular structures from experimental cryo-electron microscopy data, demonstrating results comparable to those of experts.

 Read the preprint (opens in a new window) Share Introducing CryoAnalysisBench Introducing CryoAnalysisBench Agentic cryo-EM analysis with GPT-6.2 Astra Inside CryoAnalysisBench Results Continuing the exponential growth in cryo-EM Introducing CryoAnalysisBench Agentic cryo-EM analysis with GPT-6.2 Astra Inside CryoAnalysisBench Results Continuing the exponential growth in cryo-EM Accelerating breakthroughs across life sciences will be a defining impact of AGI. If developed and deployed effectively, AI has the potential to amplify the work of scientists and help bring new medicines to patients faster. 

 Benchmarks are critical to understanding where AI can contribute and where further improvements are needed. 

 We are introducing CryoAnalysisBench, focused on understanding how GPT‑6.2 Astra can contribute to the study of molecular structures, work that underpins drug discovery work across the industry. The research specifically looks at where AI agents built on these frontier models have practical utility. 

 Introducing CryoAnalysisBench Understanding biological processes and disease depends on knowing the structures of the molecules that underpin them. Scientists use cryo-electron microscopy (cryo-EM) to visualize large molecular structures of biological complexes in near-native conditions. Turning microscope data into a structure requires substantial computation and expert judgment. Analyzing cryo-EM data can take weeks, limiting how quickly scientists can turn experimental data into biological understanding. 

 In this blog, we are demonstrating the capability of AI agents to independently carry out much of the cryo-EM analysis. GPT‑6.2 Astra can reconstruct density maps from raw microscope movies and build atomic models from supplied maps and protein sequences. GPT‑6.2 Astra approached or matched the performance of experts without relying on specialized software such as RELION or Coot, suggesting that the GPT‑6.2 family of models has intrinsic reasoning capabilities over raw cryo-EM data. 

 Rather than relying on established cryo-EM software, Astra developed its own computational methods, writing code and using intermediate results to guide its analysis. It processed thousands of raw movies, performed motion correction, picked and classified particles, and refined densities and atomic models. On some datasets, it completed analyses in just a few hours. 

 To assess these capabilities systematically, we built CryoAnalysisBench with Ligo Biosciences: a benchmark of 100 tasks that span map reconstruction, atomic model building, and local resolution improvement. CryoAnalysisBench evaluates the agents’ outputs against expert-produced structures across a diverse set of molecular complexes. 

 Agentic cryo-EM analysis with GPT‑6.2 Astra 20S proteasome Apoferritin Beta-galactosidase 70S ribosome Nitrite reductase MAVS CARD filament Cryo-EM allows scientists to determine molecular structures by imaging particles in a thin layer of ice. The microscope records noisy, two-dimensional images of particles in different orientations. To reconstruct a density map, scientists must recover the molecule’s structure from terabytes of noisy images. They repeatedly inspect intermediate results and adjust the analysis, deciding which particles to retain, which symmetries to apply and whether further refinement improves the map. Once the map is sufficiently detailed, scientists can build an atomic model that fits the density, describing the positions of individual atoms within the molecular complex. These steps require substantial computation and expert judgment, and can take weeks of work. 

 One of GPT‑6.2 Astra’s trajectories, from raw microscope movies of the 20S proteasome to a 2.2 Å map that matches the experts’ resolution. Astra completes an end-to-end map reconstruction in hours, writing its own code for each step. 

 We asked GPT‑6.2 Astra to autonomously reconstruct density maps from raw microscope movies and build atomic models from supplied maps and protein sequences. We explored how AI agents analyze data with and without specialized cryo-EM software, allowing us to test both their ability to use existing tools and their ability to develop the processing software themselves. 

 Astra used intermediate results to direct its analysis, making decisions about particle selection, symmetry and refinement. In runs without specialized cryo-EM packages such as RELION, it wrote the software it needed for motion correction, classification and reconstruction. On some datasets, it produced maps that matched the experts’ reported resolution, including the examples shown above. Given density maps and protein sequences, Astra also built atomic models, placing protein chains into the density and checking their geometry. 

 These results suggest that GPT models can reason directly over raw cryo-EM data. As AI agents continue to improve at cryo-EM processing, they could take on much of the time-consuming analysis for researchers, from implementing processing methods to interpreting intermediate results. 

 Inside CryoAnalysisBench CryoAnalysisBench assesses AI agents on 100 tasks across a diverse set of molecular complexes. These cover map reconstruction, model building, local resolution improvement and the end-to-end workflow from raw movies to an atomic model. Agents have access to scientific computing libraries, with or without specialized cryo-EM software such as RELION, along with varying amounts of scientific context. 

 For each task, an agent is given an instruction, data, and a set of scientific tools. It is launched in an isolated container with no internet access, where it performs the task autonomously. The agent’s outputs are graded against an expert-produced structure. 

 The three charts group the same 100 tasks by workflow, symmetry, and type of complex. Fifty tasks test map reconstruction, 30 test model building from a density map, 10 cover the full workflow from raw movies to an atomic model, and 10 test local resolution improvement. 

 The difficulty of cryo-EM workflows can vary enormously and depends on many properties of the complex, including its size, symmetry and conformational heterogeneity. Accordingly, CryoAnalysisBench contains a very diverse set of complexes. The benchmark spans every class of point-group symmetry, and the complexes range in mass from 40 kDa to 3.4 MDa, plus an entire adenovirus particle. CryoAnalysisBench contains membrane proteins, viruses, ribosomes, amyloid fibrils and many other types of complex. 

 Results We used CryoAnalysisBench to evaluate how well GPT‑6.2 Astra could reconstruct density maps and build atomic models across a diverse set of molecular complexes. On three standard specimens, Astra’s corrected half-map resolutions were within 0.1 Å of the deposited resolutions. It reached 1.50 Å for apoferritin, 1.76 Å for β-galactosidase and 2.03 Å for the 20S proteasome. Astra also reconstructed more challenging targets, reaching 3.17 Å for the 150 kDa influenza hemagglutinin trimer and 3.09 Å for the 110 kDa nitrite reductase. 

 On atomic model building, Astra is consistently strong at tracing the backbone and placing residues, from 60 kDa transport proteins to large assemblies such as the 360 kDa catalytic head of ATP synthase, even without access to model-building tools such as Coot. In over 80% of the complexes, its backbone closely matched the deposited structure (Cα lDDT of at least 0.85). In some cases, Astra’s model geometry also matched that of an expert-built structure, such as the huntingtin–HAP40 and SPT–ORM1 models which had fewer steric clashes and better overall MolProbity scores than the deposited structures. 

 Astra did not rely on specialized tools such as RELION or Coot to succeed on CryoAnalysisBench. All the examples above were produced in the standard Codex harness, with no internet access and no specialized tools. On map reconstruction, Astra took about half as long on average when it had no access to specialized tools. It wrote its own GPU-native analysis software, such as GPU-accelerated motion correction, classification and refinement, which often allowed it to reach expert resolution in just a few hours. 

 In some less successful cases, Astra made early decisions that hurt its performance throughout the rest of the analysis. Improving how AI agents evaluate intermediate results and revisit those decisions will be important for making their performance more reliable. 

 Six of GPT‑6.2 Astra’s maps (blue) and the deposited maps (violet), drawn to one scale; each pair is shown from the same view, as in Figure 1. Each panel shows the reward, Astra’s corrected half-map resolution at FSC 0.143, and the deposited resolution. 

 Astra’s reward and time on 30 map-reconstruction tasks in Codex, with and without RELION installed. 

 The half-map resolution of GPT‑6.2 Astra’s and GPT‑6.2 Sol’s maps in Codex without RELION against the experts’ resolution on each map task. 

 Continuing the exponential growth in cryo-EM Our results suggest that frontier AI agents are approaching practical utility in cryo-EM. Astra can carry out complex analysis workflows, make decisions based on intermediate results and develop its own processing software. Although Astra has mainly shown expert-level performance on easier complexes, these capabilities point toward a future in which scientists can delegate more of the analysis that currently requires sustained expert attention. 

 As AI agents become more reliable, they could reduce the time and effort scientists spend analyzing cryo-EM data, making it practical to study a wider range of molecular complexes. This could help researchers understand how these complexes function, how those functions are disrupted in disease and how treatments might restore them. 

 Total entries released through each year, 2000–2025. Source: RCSB PDB. 

 The number of structures determined by cryo-EM has grown rapidly following advances in electron microscopes, sample preparation, data collection and processing, which expanded what the method can resolve. AI agents could help sustain and accelerate this growth by reducing the time and effort required to analyze each new dataset. 

 Astra’s ability to develop its own processing software suggests that AI agents could also contribute to improving the methods scientists use. Together with continued experimental progress, faster and more reliable analysis could allow scientists to turn far more experimental data into structural knowledge, expanding the scale of structural biology. 

 2026 GPT Author OpenAI Keep reading View all Measuring how AI agents handle everyday wet-lab science Publication Nov 6, 2026 

 Science at the Frontier: How Scientists Use ChatGPT Research Nov 16, 2026 

 Broadening access to AI for scientists Research Nov 16, 2026
