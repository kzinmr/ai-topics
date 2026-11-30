---
type: article
source: https://arxiv.org/abs/2611.33896
title: "Looped Models are Fast Multi-Token Predictors (Floodgates)"
hn: https://news.ycombinator.com/item?id=50694426
fetched: 2026-11-30
sha256: bca17be7b18507cb641471c3587b5bb611ef8bbe58d01f9ba58f88963f868d78
---

# Looped Models are Fast Multi-Token Predictors (Floodgates)

> Note: Suleymanzade, McLeish, Kim, Kim, Bosselut. Submitted 2026-11-25. Up to 7.5x lossless decoding acceleration; 7 models / 5 benchmarks.

Skip to main content 

 Search 

 Submit 
 Donate 
 
 Log in 

 Search arXiv 

 Press Enter to search · Advanced search 

 Computer Science > Machine Learning

 arXiv:2611.33896 (cs)

 [Submitted on 25 Nov 2026]

 Title: Looped Models are Fast Multi-Token Predictors

 Authors: Ayhan Suleymanzade , Sean McLeish , Sehoon Kim , Jinwoo Kim , Antoine Bosselut 
 View a PDF of the paper titled Looped Models are Fast Multi-Token Predictors, by Ayhan Suleymanzade and 4 other authors

 View PDF 
 HTML (experimental) 

 Abstract: Looped language models can adapt computation for predicting a token without a proportional rescaling in unique model parameters by adjusting the number of loops. This property has been used for self-speculative decoding, taking shallow loops as fast drafters and deep loops as verifiers, which is effective since drafting still uses full parameters. In this paper, we show that shallow loops can be also predictive of several future tokens and leverage this to drastically accelerate the inference of looped language models. To that end, we present Floodgates, a simple self-speculative decoding method that appends a block of mask tokens as a suffix and learns via low-rank adaptation to draft these tokens in parallel. Across seven models, five benchmarks, a range of batch sizes, and both greedy and sampled decoding, Floodgates is the fastest lossless decoding method in most cases, attaining up to 7.5x acceleration. Through analysis, we show that this speedup is enabled by all-depth training of looped models, with the shallow drafter's ability to leverage full-depth computation by conditioning on deep prefix cache evaluated during verification.

 Subjects: 
 
 Machine Learning (cs.LG) ; Computation and Language (cs.CL) 

 Cite as: 
 arXiv:2611.33896 [cs.LG] 

 (or 
 arXiv:2611.33896v1 [cs.LG] for this version)

 https://doi.org/10.48550/arXiv.2611.33896 

 Focus to learn more 

 arXiv-issued DOI via DataCite (pending registration)

 Submission history
 From: Ayhan Suleymanzade [ view email ] 
 [v1] 
 Wed, 25 Nov 2026 07:16:56 UTC (2,821 KB)

 Full-text links: 
 Access Paper:

View a PDF of the paper titled Looped Models are Fast Multi-Token Predictors, by Ayhan Suleymanzade and 4 other authors
 View PDF 
 HTML (experimental) 
 TeX Source

 view license 

 Additional Features

 Audio Summary 

 Current browse context:

 cs.LG

 < prev 
 
   |   
 next > 

 new 
 | 
 recent 
 | 2026-11 

 Change to browse by:
 
 cs 
 cs.CL 

 References & Citations

 SciX 
 Google Scholar 

 Semantic Scholar 

 export BibTeX citation 
 Loading... 

 BibTeX formatted citation

 × 

 loading... 

 Data provided by: 

 Bookmark

 Bibliographic Tools 
 
 Bibliographic and Citation Tools

 Bibliographic Explorer Toggle 

 Bibliographic Explorer ( What is the Explorer? ) 

 Connected Papers Toggle 

 Connected Papers ( What is Connected Papers? ) 

 Litmaps Toggle 

 Litmaps ( What is Litmaps? ) 

 scite.ai Toggle 

 scite Smart Citations ( What are Smart Citations? ) 

 Code, Data, Media 
 
 Code, Data and Media Associated with this Article

 alphaXiv Toggle 

 alphaXiv ( What is alphaXiv? ) 

 Links to Code Toggle 

 CatalyzeX Code Finder for Papers ( What is CatalyzeX? ) 

 DagsHub Toggle 

 DagsHub ( What is DagsHub? ) 

 GotitPub Toggle 

 Gotit.pub ( What is GotitPub? ) 

 Huggingface Toggle 

 Hugging Face ( What is Huggingface? ) 

 ScienceCast Toggle 

 ScienceCast ( What is ScienceCast? ) 

 Demos 
 
 Demos

 Replicate Toggle 

 Replicate ( What is Replicate? ) 

 Spaces Toggle 

 Hugging Face Spaces ( What is Spaces? ) 

 Spaces Toggle 

 TXYZ.AI ( What is TXYZ.AI? ) 

 Related Papers 
 
 Recommenders and Search Tools

 Link to Influence Flower 

 Influence Flower ( What are Influence Flowers? ) 

 Core recommender toggle 

 CORE Recommender ( What is CORE? ) 

 IArxiv recommender toggle 

 IArxiv Recommender 
 ( What is IArxiv? ) 

 Author 

 Venue 

 Institution 

 Topic 

 About arXivLabs

 arXivLabs: experimental projects with community collaborators

 arXivLabs is a framework that allows collaborators to develop and share new arXiv features directly on our website.

 Both individuals and organizations that work with arXivLabs have embraced and accepted our values of openness, community, excellence, and user data privacy. arXiv is committed to these values and only works with partners that adhere to them.

 Have an idea for a project that will add value for arXiv's community? Learn more about arXivLabs .

 Which authors of this paper are endorsers? |
 Disable MathJax ( What is MathJax? )

 We gratefully acknowledge support from our major funders ,
 member institutions , ,
 and all contributors.

 About · 
 Help · 
 Contact · 
 Subscribe · 
 Copyright · 
 Privacy · 
 Accessibility · 
 Operational Status (opens in new tab)
