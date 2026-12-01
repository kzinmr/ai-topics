---
title: "A Language Model Architecture Whose Initial Weights an LLM Can Write as Code (Youngseong Kim)"
source: https://weights-as-code.pages.dev/
author: Youngseong Kim (Independent Researcher)
published: 2026-11-30
collected: 2026-12-01
type: article
hn: https://news.ycombinator.com/item?id=50699217
code: https://github.com/Kim-Ai-gpu/wtable-lm
sha256: 1d3bc87a59576b80c674dd0e50181a72a585fab54e2165943a1796b6ac03e111
---
A Language Model Architecture Whose Initial Weights an LLM Can Write as Code 

 A Language Model Architecture Whose Initial Weights an LLM Can Write as Code 
 Youngseong Kim 
 Independent Researcher 

 Paper 

 Code & results 

 An LLM writes the program that fills 97% of a language model's stored weights with corpus statistics, with no gradient step.
Gradient descent trains only a 103M-parameter network on top, and the model supports continual knowledge updates without training . 

 An LLM writes a program P that compiles a text corpus D into frozen sparse tables
 T = P ( D ). The Transformer reads the tables at every position, through an Engram block
 after its fourth layer and through gated fusion with its output logits, and only the network is trained.
 After pretraining, an external edit layer (dashed) adds facts without any training. 

 Abstract 
 Weight-space programming (WSP) is the idea that a frontier LLM can read and write the weights of a neural network directly,
 without gradient descent. So far, however, WSP has been limited to small networks or to sparse edits of existing models, and it has
 not been used to build a language model from scratch. We instead have an LLM write a compiler that builds the model's initial weights.
 The compiler turns 31.8B tokens of corpus statistics into a 7.96 GiB bank of sparse tables, over 97% of the model's stored bytes,
 without a single gradient step. Gradient descent then trains a 103M-parameter network on top of the frozen tables. After pretraining,
 an external edit layer adds new facts without any training, enabling continual knowledge updates. Trained on 10B tokens on a single
 GPU, the table model reaches a word-level perplexity of 46.4 on held-out FineWeb-Edu documents, 11% lower than a parameter-matched
 model without tables (52.1), comparable under standard parameter scaling laws to making the network about 1.5 times larger, and
 raises mean zero-shot accuracy on ten tasks by 1.2 points. Over 10,000 sequential WikiBigEdit edits, the edit layer answers 99.9% of
 the edited questions and 97.4% of their paraphrases, leaves 98.2% of unrelated answers unchanged, and changes perplexity by only
 0.003%, at 12 ms per fact with no gradient step. Fine-tuning and LoRA, by comparison, recall at most 36.3% of the edits and push
 perplexity above 1,000. Code and results are available at
 github.com/Kim-Ai-gpu/wtable-lm . 

 Results 
 Hover over any bar or point for exact values. 

 Same network, lower perplexity 
 Both models have the same backbone, about 103M trained parameters, and the same 10B training tokens.
 The only difference is the frozen tables. 

 Word-level perplexity on 2,000 held-out FineWeb-Edu test documents, context 1,024. The 1.5× estimate uses the
 parameter scaling law of Kaplan et al. (2020), loss ∝ N −0.076 . 

 Bigger tables keep helping 
 Keep only the most frequent fraction F of table entries in the trained model, without retraining.
 Perplexity improves with every doubling and shows no sign of saturating. 
 Show 
 Validation perplexity dev-9 accuracy 

 Zero-shot accuracy 
 Accuracy of the table model minus the baseline on ten tasks. The largest gains come on tasks that reward common
 associations between words and events. 

 lm-eval 0.4.13, zero-shot, length-normalized accuracy where available. Results on all 21 evaluated tasks are in
 the paper's appendix. 

 Adding 10,000 facts after pretraining 
 WikiBigEdit facts are applied one batch after another and never undone. The edit layer stores each fact as a record
 and trains nothing. Weight editing keeps learning the new facts but forgets the old ones and damages the model. 
 Metric 
 Update Rephrase 
 Persona Loc keep 
 Perplexity 

 Show results after 10,000 edits 
 
 EM is SQuAD-normalized exact match (%). Loc keep is the share of unrelated questions whose answer did not change.
 Perplexity is word-level on 2,000 validation documents. Time is the editing cost per fact on one T4 GPU. 

 How the edit layer adds a fact 
 Writing facts into the tables fails, because the last few tokens before an answer are almost always the same
 question template. The edit layer keeps facts outside the tables instead. 
 
 1 Store a record 
 Subject tokens, a key (the hidden state where the answer should be given) and the answer tokens. One forward pass, about 12 ms, no gradient step. 
 2 Fire only when it should 
 The subject must appear verbatim in the last 64 tokens (stored with and without a leading space, never inside a longer word), and the raw hidden state must match the key, cos( h t , k i ) ≥ 0.93. No statistics of the prompt template are needed. 
 3 Push the answer 
 The stored answer token is raised 1.5 above the current top logit, one token after another, until the answer ends. 
 
 Records are plain data, so a person or an LLM can write, inspect or delete them. A new edit for the same subject and relation replaces the old one. 

 Eighteen channels, one interface 
 Every channel answers in the same form, a short list of next-token candidates with scores, so the network only learns
 how much to trust each one at each position. 
 
 Group Predicts the next token from Channels 
 
 n-gram the last 1 to 5 tokens 5 
 Skip-gram earlier tokens, with gaps 3 
 Synonym synonym clusters of recent tokens 2 
 Concept associations between concepts 2 
 Rule explicit phrase and fact rules 2 
 In-context the current document 4 

 The first five groups are counted from 31.8B FineWeb-Edu tokens, disjoint from the network's training data. The compiler was designed by Gemini 4 Neon. 

 Citation 
 
 Copy 
 @article{202611.3172,
 doi = {10.20944/preprints202611.3172.v1},
 url = {https://doi.org/10.20944/preprints202611.3172.v1},
 year = 2026,
 month = {November},
 publisher = {Preprints},
 author = {Youngseong Kim},
 title = {A Language Model Architecture Whose Initial Weights an LLM Can Write as Code},
 journal = {Preprints}
} 

 Code and results: github.com/Kim-Ai-gpu/wtable-lm
