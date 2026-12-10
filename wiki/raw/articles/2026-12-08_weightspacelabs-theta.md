---
type: article
title: "Introducing Theta: A Foundation Model of Neural Networks"
source: https://weightspacelabs.ai/theta/
author: Boris Knyazev et al. (Weight Space Labs, University of St.Gallen)
date: 2026-12-08
collected: 2026-12-10
sha256: a903a4a27cb4f5c7b1bff9dcd56ea458ee2c3eae6fdf0eb232e14940980ce04b
---

Introducing Theta 

 Weight Space Labs · Research 

 Release · December 8, 2026 
 Introducing Theta. The first foundation model of neural networks. 
 Today's neural networks learn from text, images, or code. Theta learns from the networks themselves by encoding and decoding model weights directly. 

 Boris Knyazev 1* Urban Lutz 1* Damian Falk 2* David Jin 1* Aron Asefaw 2 Léo Meynent 2 Moritz Grävinghoff 2 Tobias Ettling 2 Konstantinos Tzevelekakis 2 Rico Städeli 2 Damian Borth 1,2 
 1 Weight Space Labs   2 University of St.Gallen   * Equal contribution 

 GitHub code 
 🤗 Hugging Face weights 

 3.2M+ open-weight models in the initial pool 
 50,000 curated training models 
 170B training weight tokens 
 3B parameters in Theta 

 TL;DR In short 

 Theta is the first-of-its-kind foundation model trained on neural network weights directly. It is the first step toward a new paradigm for training, adapting, and using AI at inference. Theta builds on Weight Space Learning , the machine learning research area that treats network weights as a data modality. 
 Theta is trained at a scale that has never been done before on weights. It is a 3B-parameter model trained on 50,000 curated open-weight neural networks from a pool of 3.2M+ Hugging Face models. It encodes any network into a compact latent embedding and decodes embeddings back into functional weights. 
 Theta's latent space is smooth and differentiable. Stable Diffusion and FLUX do not generate or edit pixels directly: they work in the latent space of an autoencoder, where moving a little changes the image in meaningful ways. Theta offers such a latent space for neural networks. You can move a network through it with gradients, in seconds, on one GPU. In Weight Space Programming , by contrast, an LLM reads weights written out as text and edits them by reasoning about them; that costs millions of tokens per model, and each edit is a discrete guess. 
 Theta is pretrained with an unsupervised objective, similarly to the first pretrained language models (e.g., GPT-1 ). Despite only being pretrained with a standard objective, it already shows multiple capabilities out of the box:

 Embed models: we use Theta to embed 50,000 Hugging Face models and show that related ones fall together in the latent space. Embedding more models with Theta could change the way we store, retrieve, and infer the lineage of models. 
 Reconstruct and refine: Theta reconstructs networks it never saw while compressing them 2×. As an example, a reconstructed ImageNet ResNet-50 achieves a top-1 accuracy of 60.4%, and 67.4% after just 10 refinement steps in the latent space (original 76.3%). As Theta is a variational autoencoder, sampling functional networks from the latent may make training of neural networks practically obsolete. 
 Latent optimization: Theta lets you train a network by moving through its latent space . For example, a small CIFAR-10 CNN reaches 66% test accuracy in 2.8× fewer steps than with Adam on its weights. Theta was never trained for this. For contrast, writing the same network by an LLM, Weight Space Programming style , took ~38k generated tokens and saturated at 31.8% ( latent optimization ). Scaling and significantly improving latent space optimization may revolutionize training paradigms. 

 What Theta can do today 

 Embed 
 Where does a new model belong? 

 94% of the time, a model's closest neighbor in Theta's latent space is from the same domain (text, vision, audio, …), over all 50,000 training models 
 See results → 

 Refine 
 Compress a ResNet-50 2×, decode it, refine it. 

 67.4% ImageNet top-1 after only 10 latent-space refinement steps (original 76.3%) 
 See results → 

 Train 
 Train a CNN by moving through Theta's latent space. 

 2.8× fewer steps to 66% test accuracy than Adam on the weights 
 See results → 

 Table of contents 

 1 Overview 
 2 Large-scale pretraining on weights 
 2.1 A model is worth 256-dimensional tokens 
 2.2 Permutation and other symmetries 
 2.3 Backbone 
 3 Dataset 
 4 Scaling dimensions & training 

 5 Results 
 5.1 Embedding models 
 5.2 Reconstruction 
 5.3 Latent refinement 
 5.4 Latent optimization 
 5.5 A smoother latent space with the KL term 
 6 Conclusion 
 Citation 
 References 

 01 Overview 

 Weights as a new data modality 
 Strong AI models have always needed long and expensive pretraining, post-training, or fine-tuning. What if we could simply generate the weights of a neural network model? 

 Recent work on Weight Space Programming showed that a frontier LLM, GPT-6 Astra, can do exactly that. Astra edited, evaluated, and reasoned about neural networks directly in weight space. It identified which game an RL policy was trained on from its raw weights, repaired a broken car-driving policy by changing 3.5% of its weights, and synthesized MinAtar game-playing policies from scratch. Remarkable, and to some readers almost unbelievable. But an LLM agent reads weights as text, at about two tokens per weight: repairing the 172k-weight car policy took 355k input tokens in a single turn, and one editing session on a 0.8B-parameter language model accumulated 1.5 million tokens . Reading every weight of even a small language model would take hundreds of millions to billions of tokens of a frontier model, far more than ordinary fine-tuning costs. LLM tooling like Python can help to reduce the token budget, but what about specialized weight-space tools for this? 

 Rather than using a general LLM with off-the-shelf tools, a model designed to treat weights as a data modality could change how neural networks are trained, adapted, or even used at inference. The research community has been converging on this idea for years , but no such model existed at scale. Until now. 

 We introduce Theta, the first foundation model of neural networks. Theta is a 3B-parameter model trained on 50,000 open-weight models, curated from more than 3.2 million models on Hugging Face. It compresses arbitrary models into a compact latent space in which you can read and optimize , as well as potentially edit and generate , neural networks. 

 Theta builds on several years of research in Weight Space Learning , the study of what can be learned from neural network weights and how. Milestones include predicting a network's accuracy from its weights , generating weights with hypernetworks and generative models , symmetry-aware architectures for weights , datasets of model zoos , scaling weight autoencoders to larger and more diverse models , learning from models in the wild, such as HuggingSANE , aligning weights with the data they were trained on , and recently, diffusion over humanoid robot policies , and many more. The field is now working toward shared benchmarks , and toward charting the millions of public models as one connected atlas . 
 Theta's most direct predecessors are SANE and a follow-up backbone trained on models collected from public hubs instead of lab-made zoos . Falk et al. showed that a weight encoder can learn from the messy, heterogeneous models of Hugging Face, an important stepping stone for Theta. It used about 2,000 vision models and a deterministic autoencoder. Theta takes the idea to large-scale pretraining on 50,000 models from every domain and to 3B parameters, and adds a variational latent space and text conditioning. 

 We are releasing Theta on 🤗 Hugging Face , with code examples on GitHub , so that everyone can build on top of it and explore new ideas using it. 

 02 Method 

 Large-scale pretraining on model weights 
 Our core idea follows the success of pretrained language models such as GPT . That success came from scaling the training data and the model , together with research advances that made the scaling work: the Transformer , memory-efficient attention , and improved optimizers . Scaling at this level is only possible with unsupervised or self-supervised learning , where no labels need to be collected. Language models get there with next-token prediction. Theta is instead trained to reconstruct model weights from a compressed latent embedding, similar to how masked and variational autoencoders learn from images . 

 2.1 A model is worth 256-dimensional tokens 
 Language models split text into tokens from a vocabulary of frequent character groups. Vision transformers split images into patches . We tokenize weights by slicing every weight matrix into tokens of 256 weights, row by row, that is neuron by neuron , so that each neuron's incoming weights stay together. A wide matrix gets several tokens per row, and a row that does not fill its last token is zero-padded. One-dimensional parameters, such as LayerNorm weights, are treated like a single row split into 256-weight tokens. Each token also records its position, [row, column] , within its tensor; the layer information is encoded separately using LAPE, our novel language-augmented positional embedding ( Section 2.3 ). 
 Every model thus becomes an N × 256 matrix, where N is the sequenc

## HN discussion highlights (item 50823377, 561pts)

[proc0] Very interesting. I'm struggling a bit to understand exactly what this is. Is it a n LLM that generates other LLMs? I'm getting that from here: > We see immense potential in further scaling and post-training Theta for specific prompts: generating a model for a given dataset, optimizing and nowcasting training runs, distilling a large model into a small or specialized one on the fly If so, that is really interesting. Instead of mixture of experts it will generate an expert on the fly or something like that? I can see some applications like doing

[sailfast] Fascinating. Not a PHD or anything close here but it occurs to me this is the same sort of compression that occurs with facts and existing models. You can spit out terabytes worth of facts from a 2GB local model. So perhaps this enables larger models to be derived on smaller hardware eventually? Might be thinking of this wrong but that seems like one potential path in that VAE diagram. Prompt is “show me the result like you’re Kimi XXX” and you get close?

[oofbey] This seems to me like the most promising path towards recursive self improvement RSI I’ve seen yet. The idea that you could just prompt an LLM to make itself better has always struck me as naive - the kind of thing a CEO would say to investors because they want it to be true, not because it has any chance of working. Having a NN that works directly in parameter space doesn’t immediately solve the problem, but it’s an original enough take to have a chance I think.

[reasonableklout] Is this a desirable path to RSI though? How can humans audit and understand the weight-space updates? At least with training-based RSI loops it is possible to audit the training code and understand (for example) reward functions for RL passes.

[suddenlybananas] The toy example of training a CIFAR-10 CNN on figure 15 shows a ~3.5% improvement over Adam from 67.1 to 70.7, which really does not seem that impressive or anything like RSI.

[thelisu] This is just a prototype though. Seeing GPT-1, I would not have expected its descendants to solve Riemann.

[binary132] I don’t know why you’re getting downvoted, “model that generates models” is probably the most obvious step in the direction of RSI

[oofbey] Probably for calling RSI naive. Lots of people believe the hype. Not me. The best RSI can accomplish today is benchmaxxing, which we all know is not helpful.

[vatsachak] Not necessarily, because an LLM has been trained on all sorts of interpretability and deep learning practice.

[octoberfranklin] A PDF paper, in traditional dry academic arxiv style, references and equations, would be nice. Webpages are cool but they have to serve a marketing purpose, so they aren't a replacement for papers. Looking forward to the paper whenever it arrives. PS, tried to print out the webpage to take it on an airplane and, as usual, browsers mangle the printout... all the images are gone, etc, it's a mess. This is why we still PDF.

[esseph] > PS, tried to print out the webpage to take it on an airplane and, as usual, browsers mangle the printout... all the images are gone, etc, it's a mess. This is why we still PDF. Print the webpage to PDF with background images enabled, and then print the PDF itself. That has historically worked very well for me.

[jakobloekke] Same week the new Danish X/Twitter alternative https://om.theta.dk/ launched. Why does it seem like everybody on the planet are getting the same ideas simultaneously these days?

[k0dyn] > Why does it seem like everybody on the planet are getting the same ideas simultaneously these days? Homogenization. Also called scale. The greater the convergence of inputs, the greater the convergence of outputs.

[dragonwriter] Two unrelated efforts (which probably had very different lead times) using the sams Greek letter in the name of efforts in unrelated domains announced in the same week is hardly evidence that “everybody on the planet are getting the same ideas simultaneously these days”
