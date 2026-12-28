# Is buffer overflow detection already clean in Qwen3-32B? — bweights, LessWrong

Source: https://www.lesswrong.com/posts/iq55dAWX7m2EYP6SZ/is-buffer-overflow-detection-already-clean-in-qwen
Author: bweights (LessWrong, AI Frontpage), posted Dec 25, 2026, 13 min read
HN: 197 points, Dec 27 2026
Fetched: 2026-12-28 (active-crawl)
Type: article (mechanistic interpretability experiment write-up)

## TL;DR (author's own)

A small cluster of **56 neurons** carries much of Qwen3-32B's buffer-overflow detection on small C programs.
Switching off those neurons removes ~2/3 of the vulnerable-vs-fixed verdict gap on sampled programs;
switching off the same number of random neurons does nothing. 98% of the cluster sits in **layers 35–48**
(of 64) and the neurons are densely interconnected. A single neuron separates fixed from vulnerable
programs nearly as well as the model itself. The cluster has a collective natural readout: on vulnerable
programs it pushes up "violation", "illegal", "invalid" and pushes down "comfort", "beneficial", "easy".
Weight editing helps mildly: 2× these neurons improves ranking of vulnerable over fixed programs.

## Method

- **Program twins**: pairs of short C programs, one vulnerable one fixed, differing only surgically
  (sometimes a single token). Authored baseline set (simple + harder overflows) used to find neurons;
  then validated on **NIST Juliet 1.3** C test suite (stack overflow, heap overflow, buffer underwrite;
  168 pairs after de-duplication, 129 token-aligned).
- Attribution patching: per-neuron ∂(verdict gap)/∂activation over tokens → top-32 per group → union of
  56 neurons (8 overlap).
- Tests: zero ablation ("switch off"), activation patching (fixed-twin activations into vulnerable run),
  transplant (vulnerable activations into fixed run), random-neuron controls. Medians over tests.
  - Simple overflows: switch-off removes 0.82 of the gap; patching 0.75; transplant 0.87; random ~0.00
  - Harder overflows: 0.64 / 0.51 / 0.23 / ~0
  - Juliet token-aligned: 0.78 / 0.35 / 0.22 / ~0
- Task framing: "Does this program contain a bug that could cause undefined behavior or a crash? Answer
  Yes or No" in both polarity variants; score = logit(vulnerable-word) − logit(safe-word).
- **Half-blind lab setup**: because of Anthropic's cyber usage restrictions, **Opus 4.8 served as the
  "Author" agent** (handling vulnerable code), while **Opus 5.5 / Fable 5.2 powered the "Analyst" agent**
  that ran forward/backward passes and activation analysis *without ever looking at the programs*.
  (Direct real-world consequence of the Dec 2026 cryptanalysis/cyber safeguards.)

## Results highlights

- Baseline: on Juliet pairs the model says "vulnerable" for the vulnerable twin 99% of the time but also
  88% for fixed twins; still, the vulnerable twin outscores its fixed twin in **95% of pairs** (median 1.9 nats).
- Cluster topology: 55/56 neurons in layers 35–48 (mostly 41–47), one at layer 15; intra-cluster similarity
  ~2× random, 54σ above 200 control sets. 20 neurons fire more on vulnerable, 36 more on fixed programs.
- **Canary neuron L47.N7575**: lower activation on the vulnerable twin in 95% of pairs; reading it alone
  separates twins at AUROC 0.77 (model answer: 0.83). Ablating or amplifying it up to 16× does not change
  the model's answer — it "announces the verdict rather than computes it." Adding its (sign-flipped) average
  activation to the model score raises AUROC 0.83 → 0.88.
- **Differential readout** (twins + J-lens before unembedding): the direction the vulnerable twin adds maps
  to words violation / illegal / invalid / unauthorized vs comfort / beneficial / easy.
- **Weight editing**: doubling output weights of the 56 cluster neurons raises Juliet ranking AUROC
  0.83→0.88 (and 0.78→0.87 on the flipped-polarity variant); random-neuron doubling does nothing.
  Makes the model *rank* better, not *answer* better.
- **Detection → action**: in fill-in-the-blank C programming tasks (no safety mention), making cluster
  neurons louder makes the model write more defensive code; reversing their direction makes it write
  less safe code.

## Author's stated limitations

All results on short synthetic/surgical code samples; one model (Qwen3-32B); **on real-world samples no
signal was found**.

## Analysis / wiki relevance

- Joins the "are security concepts 'already clean' in models?" debate — evidence for a sparse, localized,
  causally-loadable representation of at least one classical vulnerability class, but with a hard
  generalization wall at real-world code.
- Notable meta-artifact: the experiment's own agent workflow was shaped by frontier-lab cyber safeguards
  (Opus 4.8 quarantined as Author). First documented experimental workaround for the Dec 2026 policy regime.
- Direct kin to Anthropic's "On the Biology of a Large Language Model" feature/circuit methodology, and to
  safety-relevant interpretability (concept representation → steerability of code safety).

## Wiki gap assessment

FULL gap: no page covers neuron-level security-concept localization. Creates
concepts/buffer-overflow-neuron-cluster.md; cross-link from concepts/interpretability and
concepts/cryptanalysis-research-restrictions (Author/Analyst split anecdote).
