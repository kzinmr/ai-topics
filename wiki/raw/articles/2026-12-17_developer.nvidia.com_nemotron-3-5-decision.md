---
title: "NVIDIA Nemotron 3.5 Decision Brings Fast, Accurate Decisions to AI Agents"
date: 2026-12-17
source: https://developer.nvidia.com/blog/nvidia-nemotron-3-5-decision-brings-fast-accurate-decisions-to-ai-agents/
source_note: "NVIDIA Technical Blog (Karpas, Maghoumi, Motamedi)"
type: article
sha256: 6288e129b63a7c0368a2d59d9e2f0c1501d2e8160722e2ee6a293aefd3fc8d69
---

# NVIDIA Nemotron 3.5 Decision Brings Fast, Accurate Decisions to AI Agents

NVIDIA Nemotron 3.5 Decision Brings Fast, Accurate Decisions to AI Agents | NVIDIA Technical Blog 

 DEVELOPER 

 Home Blog Forums Docs Downloads Training 

 Join

 Technical Blog 

 Subscribe

 Related Resources 

 Agentic AI / Generative AI 

 English 中文 

 NVIDIA Nemotron 3.5 Decision Brings Fast, Accurate Decisions to AI Agents 

 Dec 15, 2026

 By Udi Karpas , Mehran Maghoumi and Maryam Motamedi 

 Like

 Discuss (0)

 L 
 T 
 F 
 R 
 E 

 Every step an AI agent takes comes with small judgment calls. Which tool should this step use? Is this action safe to run? Is this retrieved passage actually relevant? Should this request go to a larger model or get escalated to a person? Each one is a bounded choice from a short list of options, and they multiply with every step. If a large language model has to reason through and write out every one of those answers, your agent gets slower and more expensive with each decision.  

 Decision calls are already a large share of AI traffic, despite being new: Decision models reached over 20% of all requests on OpenRouter from mid-September to late October 2026 . The category only emerged in mid-September and by late October was drawing more requests than any other type of model except text models. 

 NVIDIA Nemotron 3.5 Decision —an open, customizable 8B model that’s available today—addresses this problem. The first decision model from NVIDIA makes fast, accurate choices from a set of options you define. It makes routine calls quickly, including security checks before an agent acts, which makes agents more efficient and more secure. Its probabilities let your application hand low-confidence calls to a larger model or a person.  

 This post will walk through what Nemotron 3.5 Decision is and where it fits in an agentic system. The model sits on the speed-accuracy frontier on two independent leaderboards: the Decision Index on Hugging Face, where it’s the fastest model with 5 billion to 10 billion parameters, and EXO Labs’ local.ai benchmark on NVIDIA DGX Spark. 

 Video 1. A demo of Nemotron 3.5 Decision 

 What is Nemotron 3.5 Decision? 

 Most language models answer by writing. Ask a chat model “Is this customer support ticket urgent?” and it often writes you a paragraph. Your application then has to parse a yes or a no out of that paragraph, with no idea how sure the model was. 

 Decision models work differently. You give them three things: 

 A state: The evidence. For example, a support ticket, a document, a proposed agent action, or the latest stretch of a reasoning trace. The state can be plain text or JSON. 

 A question: What you want decided. 

 The options: A choice from a list, a yes or no, or a score on an ordered rubric. 

 The model reads all of it at once and returns a probability for every option, without generating any text. 

 Figure 1. Nemotron 3.5 Decision reads a state, a question, and its options at once, and returns a probability for every option 

 One model, two modes 

 Nemotron 3.5 Decision can answer your questions in two modes, and you can switch between them. In fast mode, it reads the state once and answers every question about it in the same pass, which saves time and compute when you ask several questions about the same input. In accurate mode, it reads the state together with each question, so it can interpret the evidence in light of what’s being asked. That pays off on long inputs, where the same passage can matter differently depending on the question. 

 How accurate and fast is it? 

 On the Decision Index , Nemotron 3.5 Decision’s median latency is about 18 ms per decision on one NVIDIA RTX PRO 6000, the lowest of any model with 5 billion to 10 billion parameters. Models its size that score higher take longer per decision, and the only faster models on the board are much smaller and score far lower. 

 And in EXO Labs’ independent local.ai benchmark , Nemotron 3.5 Decision lands on the speed-accuracy frontier on NVIDIA DGX Spark (Figure 2). The benchmark averages four evaluations and times each task end to end on DGX Spark. 

 Figure 2. local.ai Decision Index versus single-shot latency on NVIDIA DGX Spark, from EXO Labs’ independent local.ai benchmark. Faster is to the right. 

 Where does it fit in an agent?  

 Anywhere your agent asks itself a question with a short list of possible answers, there’s a decision Nemotron 3.5 Decision can make. Leaders like CrowdStrike, Docusign, Factory, Harvey, Plurai, SAP, ServiceNow, Thoughtworks, and WRITER are working with Nemotron 3.5 Decision across security, routing, reranking, and more.  

 Secure: Is this input a prompt injection attempt? Does this tool call or code change meet your security policy before it runs, or should a person take a look?

 CrowdStrike fine-tuned the model to triage cybersecurity detections, achieving a 15% relative improvement in accuracy at approximately one-fifth of the compute on an evaluation dataset. 

 Harvey, an AI platform for legal and professional services, tested it on legal safety checks and found “it had the fewest false positives of the models we compared.” 

 In a banking-assistant benchmark from Thoughtworks, a global technology consultancy, it caught more hidden prompt injections (59 of 66) and more customers typing sensitive data (72 of 72) than Nemotron 3.5 Lightning reasoning through the same checks, and ran all the checks in 0.48 seconds per message instead of 14.2 seconds. 

 Route: Which model, tool, or data source should handle this request. Pair it with NVIDIA NeMo Switchyard , which can use a decision model such as Nemotron 3.5 Decision as the classifier that picks a model for each task.

 Factory, which builds coding agents for the enterprise, tested it inside its frontier agent, Droid, to select tools and skills and to triage team-chat messages. 

 ServiceNow delivers this pairing as part of Arc, a secure, personal AI agent purpose-built for the enterprise with the ServiceNow Super Intelligence Control Tower and NVIDIA OpenShell, matching each task to the right model and routing work to more cost-efficient options on each deployment. Arc works with NVIDIA RTX Spark, using Switchyard to route tasks to local models, when possible. 

 Triage: What is this message or document about, does it follow your business rules, and where should it go next?

 SAP tested the model to decide in an invoice-to-pay workflow: With the business rule stated in the prompt, it answered 98.7% of 4,062 held-out decisions correctly. It also caught duplicate invoices in nearly 100% of cases.  

 Post-train it on your own decisions 

 Every team draws its lines a little differently: your labels, your rubrics, your thresholds. Because Nemotron 3.5 Decision is open, you can post-train it on your own examples with the open recipes in NVIDIA NeMo AutoModel and PyTorch .  

 Early-access partners have already post-trained it: 

 Docusign : Early experiments with Nemotron 3.5 Decision showed gains across two tasks. On document classification, a short LoRA run raised F1 from about 66% to 82%. On a separate evaluation task on a legal benchmark, a fine-tune of about three hours on one GPU raised agreement with reference judgments from about 93% to 94%.  

 Plurai : Post-trained Nemotron 3.5 Decision on its own decision benchmark, lifting its score from 37.6% to 52.3%. 

 WRITER: Post-trained Nemotron 3.5 Decision to build Palmyra Signal, its decision model for scoring leads and evaluating intent, with a 17-point improvement in accuracy in guiding marketing agents on lead scoring and next best action. 

 Figure 3. Results before and after early-access partners post-trained Nemotron 3.5 Decision on their own tasks 

 Get started with Nemotron 3.5 Decision 

  One model covers many decisions. Change the question, and the same model routes a request to the right model or tool, checks an agent’s action for security risks, judges a retrieved passage, or sorts incoming messages.  

 Get Nemotron 3.5 Decision on Hugging Face ( NVFP4 , recommended, or BF16 ). 

 Try it hosted on OpenRouter or BLACKBOX.AI , or deploy it on Amazon SageMaker JumpStart, Google Cloud ( Gemini for business or Google Kubernetes Engine ), or Microsoft Foundry. 

 Run it on GPU clouds and inference providers including Baseten , Crusoe, DeepInfra , GMI Cloud, and Lambda. 

 Try the developer examples . 

 Fine-tune it with the open post-training recipes in NVIDIA NeMo AutoModel or PyTorch . 

 Deploy it with NVIDIA NIM on NGC . 

 Run it locally or on your own GPUs with vLLM , SGLang , or llama.cpp . 

 Questions? Join us on the NVIDIA Nemotron developer forum . We’re excited to see what you build. 

 Discuss (0)

 Like

 Tags 

 Agentic AI / Generative AI | Developer Tools & Techniques | General | Nemotron | Intermediate Technical | News | AI Agent | featured | LLMs | Machine Learning & Artificial Intelligence 

 About the Authors

 About Udi Karpas

 Ehud (Udi) Karpas is a senior product manager at NVIDIA and is interested in language models and their use in practical applications. He received his Ph.D. in computational Neuroscience from the Weizmann Institute of Science.

 View all posts by Udi Karpas 

 About Mehran Maghoumi

 Mehran Maghoumi is a senior deep learning developer advocate at NVIDIA, focusing on generative AI and the NeMo framework ecosystem. Prior to that, he was a senior deep learning engineer at NVIDIA, focused on parking space perception in surround camera systems for the NVIDIA DRIVE platform. He holds a PhD in Computer Science from the University of Central Florida.

 View all posts by Mehran Maghoumi 

 About Maryam Motamedi

 Maryam Motamedi is a product marketing lead for AI software at NVIDIA. She brings decades of cross-industry experience in media/AdTech, streaming, retail, and telecom. Maryam specializes in translating cutting-edge technology into real-world solutions, helping developers and enterprises build AI-powered applications that redefine how we connect, work, and interact.

 View all posts by Maryam Motamedi 

 Comments 

 Related posts 

 Enable Real-Time AI for High-Speed Data Acquisition with NVIDIA DAQIRI

 Enable Real-Time AI for High-Speed Data Acquisition with NVIDIA DAQIRI 

 Transform Video Into Instantly Searchable, Actionable Intelligence with AI Agents and Skills 

 Transform Video Into Instantly Searchable, Actionable Intelligence with AI Agents and Skills  

 CUDA Tile Programming Now Available for BASIC!

 CUDA Tile Programming Now Available for BASIC! 

 Deploying Disaggregated LLM Inference Workloads on Kubernetes

 Deploying Disaggregated LLM Inference Workloads on Kubernetes 

 Introducing Nemotron 3 Super: An Open Hybrid Mamba-Transformer MoE for Agentic Reasoning

 Introducing Nemotron 3 Super: An Open Hybrid Mamba-Transformer MoE for Agentic Reasoning 

 Theme 

 Light 

 System 

 Dark 

 Close 

 Previous 

 Next 

 L 
 T 
 F 
 R 
 E
