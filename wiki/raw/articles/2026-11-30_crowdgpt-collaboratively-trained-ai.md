---
title: "CrowdGPT — A Collaboratively Trained AI (community-driven AI lab)"
source: https://www.crowdgpt.net/
published: 2026-11-30
collected: 2026-12-01
type: article
hn: https://news.ycombinator.com/item?id=50705136
sha256: 105856fceb6d3a44b6e3200a0bf18154186b8b96f5be3430c0ac3a6113b67720
---
CrowdGPT 

 View roadmap 
 × 

 C 
 CrowdGPT 

 English 
 Français 
 Deutsch 
 Español 
 Türkçe 
 简体中文 

 source 

 C 
 CrowdGPT 

 home 
 install 
 about 
 status 
 leaderboard 
 
 submit 
 beta 
 
 contact 

 Source on GitHub 

 AI owned by everyone . 
 
 CrowdGPT is building the world's first $0, datacenterless, 100% open AI. Run the app on your computer, and the model gets better.

 Install now 

 Star on GitHub 

 Discord 

 — 
 Epoch 

 — 
 GPUs currently active 

 — 
 Tokens processed 

 — 
 Held-out loss 

 Where contributors are 

 Active now 
 All time 

 Hover a country 

 What is CrowdGPT? 
 CrowdGPT is a community-driven AI lab. Traditional AI projects train their models behind closed doors; CrowdGPT does the opposite. It skips the AI race and the new datacenters, and uses the computers people already own to train one shared AI model. 
 
 Research & benchmarks 

 The CrowdGPT client 
 On Windows, Linux or macOS the desktop app shows live model predictions, loss history and training stats. The headless client runs in any terminal or on any server, with CUDA, ROCm, MPS, XPU or CPU support. You can stop either at any time. 
 
 Find CrowdGPT on 
 
 GitHub 

 Huggingface 
 
 Reddit 

 A new paradigm for training AI. 
 A single company training a frontier model uses thousands of A100s in a datacenter. Most people don't have that hardware. But millions of people have gaming PCs with RTX cards sitting idle. CrowdGPT uses that compute, and the model that gets trained belongs to everyone who helped build it. 
 
 Read technical report 

 Privacy first. 
 Your GPU trains on 10MB data chunks streamed from the public CrowdGPT dataset on HuggingFace; a dataset anyone can inspect or contribute to. No personal files, browser history, or local data are ever accessed or transmitted. 

 More ecological. 
 Trains on consumer GPUs that are already powered on. CrowdGPT requires no new datacenters, no additional hardware manufacturing, which is a huge tradeoff of traditional AI. 

 Transparent. 
 The client is a single, human-readable Python file that anyone can audit and modify. Model weights are downloadable, 100% free and open on HuggingFace. View server logs 

 A note on trust 
 The client is a single open-source Python file which is human-readable. It downloads public training data online, trains locally and uploads only the model update. It cannot access your files or compromise your machine. 
 The server is protected too. Every update is validated for size, NaN values and norm bounds before it is cross-validated by peers, and repeat offenders are banned from the project. 
 Read the source before you run it. 

 Help the project grow. 
 Every contribution, even the smallest, makes the model better. Run a client, star the repo, or open an issue. 
 
 Installation guide 
 Open an issue 

 home / install 
 Install the client 
 Install everything with one command. Even if you don't have python/git installed. 

 App requirements 
 
 ~6 GB of free disk space. PyTorch alone is around 2.5 GB. 
 A discrete GPU is strongly recommended. NVIDIA (CUDA), AMD (ROCm / DirectML), Apple Silicon (MPS) and Intel Arc (XPU) are all supported. 
 A stable internet connection for streaming model weights and dataset chunks. 
 CPU-only mode works, but is extremely slow. 
 
 The installer handles everything else: GPU detection, the correct PyTorch wheel, Python and Git if missing, and an isolated virtual environment. 

 One-line install Recommended 
 Copy this into your terminal. It downloads the installer, auto-detects your hardware, and starts the client. 

 Linux 
 macOS 
 Windows 

 bash 
 copy 

 $ curl -sSL https://raw.githubusercontent.com/Vxtzq/CrowdGPT/main/install.sh | bash 

 zsh 
 copy 

 $ curl -sSL https://raw.githubusercontent.com/Vxtzq/CrowdGPT/main/install.sh | bash 

 powershell 
 copy 

 PS> cmd /c "curl.exe -fsSL -o install.bat https://raw.githubusercontent.com/Vxtzq/CrowdGPT/main/install.bat && install.bat" 

 Prefer to install manually? See GitHub → 

 How the installer works 

 Detect hardware. Installs the right dependencies for your Graphics Card. 

 Install dependencies. Python and Git are installed if missing, then PyTorch from the correct index and the project's requirements; everything is inside an isolated virtual environment so nothing touches your system Python. 

 Launch. Downloads the model weights from HuggingFace, streams a dataset chunk, and starts training. You can stop at any time. 

 home / about 
 How it works 
 Four steps turn a small slice of online, curated text into one shared model. 
 
 Read the technical report 

 Diagram unavailable 
 How CrowdGPT coordinates a bunch of independent GPUs to train a single language model. 

 1. Assignment 
 When your device connects, the server gives it one 10MB slice of the public CrowdGPT dataset and the latest model weights. The dataset is open and curated; weights come from HuggingFace and the slice streams in over HTTP Range requests. 

 2. Local training 
 Your GPU trains on that curated data, then keeps only the difference: the "delta", between the original weights and the new ones. Nothing personal on your computer is read. 

 3. Validation 
 The client compresses the delta and sends it back. The server validates it and rejects it if: 
 
 ✓ it contains NaN or Inf values. 
 ✓ its size does not match the model architecture. 
 ✓ its norm falls outside statistically acceptable bounds, which blocks poisoning. 
 ✓ it drifts too far from other users' baseline. 

 4. Aggregation 
 Valid deltas are averaged into the global model on a fixed schedule; every new version is published to HuggingFace so anyone can test or audit it. 

 1B 
 Parameters 
 Dense Transformer 

 151K 
 Vocabulary 
 Qwen3 Tokenizer 

 24 
 Layers 
 Grouped-Query Attention 

 BF16 
 Precision 
 Native GPU Support 

 home / status 
 
 Network Status 

 checking 

 Real-time metrics of the CrowdGPT federated training network. 

 — 
 Contributions 
 Submitted model updates 

 — 
 Tokens Processed 
 Across all clients 

 — 
 Active Clients 
 Currently training 

 — 
 Held-out loss 
 Awaiting evaluation 

 Token goal 
 — 

 — 

 Training loss history 
 — 

 Waiting for data… 

 Aggregated loss 

 Contributions 
 Pools merged per hour, last 7 days (UTC) 

 00 06 12 18 23 

 Training Pools by Hardware 
 See which device types are actively training vs. waiting for more pool members. 

 Roadmap 
 What we have shipped, what we are building right now, and what comes next. 

 01 

 Crowd-v1 
 Shipped 
 
 A 1B model pretrained entirely by the community on consumer GPUs, released openly on Hugging Face. 

 02 

 Crowd-v1.5 
 In progress 
 
 The next base model. Same pipeline, rebuilt from scratch with a stricter aggregation and cross-check. 

 03 

 Crowd-v2 
 Planned 
 
 Trainable on any device: faster and more memory efficient, with 2B dense parameters and 1B engram parameters. 

 See what's happening under the hood 
 The coordinator writes everything it does to a plain stdout log: shards assigned, updates received, validation failures, aggregation rounds. You can view the whole history with the click of a button. 
 
 View server logs 

 What the numbers mean 
 
 Contributions: total model updates submitted across all contributors. 
 Tokens Processed: cumulative tokens trained on by every GPU in the swarm. 
 Active Clients: GPUs that have pinged the coordinator in the last 10 minutes. 
 Model Loss: cross-entropy loss of the most recently aggregated update. 
 
 Stats refresh automatically every 15 seconds from the HuggingFace CDN. The global model weights are pushed to HuggingFace every 4 hours after aggregated updates complete. 

 home / leaderboard 
 Contributor Leaderboard 
 The top contributors powering the CrowdGPT training run. Rankings are based on total tokens processed. 

 Users 
 Countries 

 All time 
 Weekly 
 Daily 

 Rank 
 Username 
 Tokens 
 Steps 
 Trust Score 
 Submissions 

 Loading leaderboard... 

 Rank 
 Country 
 Tokens 
 Contributors 
 Share 

 home / submit 
 Submit training data 
 Help grow the CrowdGPT dataset. Submit text or files to the training queue. All submissions are reviewed by maintainers before being added to the public dataset. 

 What can I submit? 
 
 Plain text, documents, or any text corpus (.txt, .md, .json, .jsonl, .csv). 
 Public domain, permissively licensed, or your own original work. 
 No personal information, no copyrighted material you don't own, no malicious content. 
 
 The dataset is fully open and mirrored on HuggingFace. Nothing you submit here is used for training until it has been reviewed by a maintainer. 

 Submit to the training queue 
 BETA 

 Your display name 
 (optional) 

 Text content 

 Or upload files 

 ⇪ 
 Click or drag files here 
 .txt, .md, .json, .jsonl, .csv - max 50 MB 

 Submit to queue 

 home / contact 
 Get in Touch 
 Questions, bug reports, or interested in running your own coordinator? Reach out. 

 GitHub Issues 
 The best place to report bugs, request features, or discuss technical details of the federated logic. 
 github.com/Vxtzq/CrowdGPT/issues 

 Email 
 For business inquiries, partnership opportunities, or sensitive security disclosures. 
 [email protected] 

 Hosting 
 The primary coordinator API is proudly hosted and maintained by Xevex. 
 xevex.dev 

 Model Weights 
 All trained model checkpoints and configuration files are publicly available on HuggingFace. 
 huggingface.co/Vxtzq/crowd-v1.5 

 Is my data safe when I run the client? 
 Yes. The client streams 10MB chunks from the public CrowdGPT dataset on HuggingFace, a dataset anyone can inspect or contribute to. Your personal files, browser history and any other local data are never accessed or transmitted. Only the mathematical weight delta leaves your machine. 

 How much disk space do I need? 
 Around 4 GB free. The model weights take about 1.3 GB in bf16, each dataset chunk is only 10 MB and streamed on demand, and local checkpoints for delta computation add about 1.3 GB. The client auto-cleans old checkpoints, so disk usage stays stable over time. 

 Does it work on AMD or Apple Silicon? 
 Yes. NVIDIA GPUs via CUDA are recommended for best performance. AMD GPUs are supported through ROCm on Linux (the installer picks the right ROCm wheel automatically), and on Windows AMD users can either use DirectML or run the Linux installer inside WSL2. Apple Silicon M1, M2 and M3 Macs work via the MPS backend, which is bundled with the standard macOS PyTorch wheel. CPU-only mode is supported but very slow. 

 Do I need to install Python or Git first? 
 No. The installer detects whether Python and Git are present and installs them automatically if they are missing (using your system package manager on Linux, Homebrew or the official installer on macOS, and winget or the official installers on Windows). Everything is installed into an isolated virtual environment so it doesn't affect the rest of your system. 

 Why did I used to get the CPU build of PyTorch? 
 The default PyPI wheel for torch is CPU-only on every platform. The previous install instructions used pip install -r requirements.txt , which pulled that CPU wheel even on machines with NVIDIA or AMD GPUs. The new installer explicitly picks the correct index URL (cu124, cu118, rocm6.1, xpu, or cpu) based on your detected hardware, so this can't happen anymore. 

 Can I run this on a CPU? 
 Technically yes, and the installer has a CPU fallback, but it will be extremely slow. The client is optimized for CUDA-enabled NVIDIA GPUs. If no GPU is detected it will fall back to CPU, but contributing meaningful compute will take significantly longer. 

 How are malicious updates prevented? 
 The coordinator enforces strict validation. Every submitted delta is checked for NaN/Inf values, exact size matching and norm bounds. Updates that deviate too far from expected statistical distributions are rejected, and repeat offenders are temporarily banned by subnet. 

 Server Logs 
 Close 

 CrowdGPT - GPL3.0 License - server.crowdgpt.net proudly hosted by xevex 
 
 GitHub 
 Docs 
 Roadmap 
 Discord 
 Contact
