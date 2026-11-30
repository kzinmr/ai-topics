---
type: article
source: https://arxiv.org/abs/2609.37693
title: "FP64 Is All You Want, INT8 Is All You Need, FP4/6/8 Is All You Have"
hn: https://news.ycombinator.com/item?id=50685643
fetched: 2026-11-30
sha256: e3ee97412502e2265d22a0b55e365aee3761e9406f372e026b20c36f7725b755
---

# FP64 Is All You Want, INT8 Is All You Need, FP4/6/8 Is All You Have

> Note: Mazumder, Calotoiu, Hoefler (ETH). Ozaki-scheme family posed as a combinatorial program minimising low-precision GEMM count; up to 83x over native FP64 on B300. Marked preliminary.

Skip to main content 

 Search 

 Submit 
 Donate 
 
 Log in 

 Search arXiv 

 Press Enter to search · Advanced search 

 Computer Science > Distributed, Parallel, and Cluster Computing

 arXiv:2609.37693 (cs)

 [Submitted on 29 Sep 2026]

 Title: FP64 Is All You Want, INT8 Is All You Need, FP4/6/8 Is All You Have

 Authors: Pratyai Mazumder , Alexandru Calotoiu , Torsten Hoefler 
 View a PDF of the paper titled FP64 Is All You Want, INT8 Is All You Need, FP4/6/8 Is All You Have, by Pratyai Mazumder and 2 other authors

 View PDF 
 HTML (experimental) 

 Abstract: Ozaki scheme II emulates FP64 matrix products with INT8 ones through residues modulo pairwise coprime moduli, and variants for FP8 and FP4 have followed. We treat these schemes as one family and pose the choice of a scheme as a combinatorial program that minimizes the number of low-precision GEMMs. Given, for each modulus, a finite set of ways to compute products modulo it from low-precision GEMMs, we find the choice of moduli and ways with the fewest GEMMs, for any format, accumulator and inner dimension, and derive lower bounds on the GEMM count over the whole family. Applied to the formats of current GPUs, the method gives the first FP6 schemes, an FP8 scheme with fewer GEMMs than any previous one, and an FP4 scheme that the bounds show needs the fewest GEMMs of any scheme in the family whose moduli lie in a stated range. Implemented on three Blackwell GPUs, the INT8, FP8 and FP4 schemes run faster than native FP64, up to 83x on B300.

 Comments: 
 12 pages. Preliminary version; an extended version with the proofs, the search details and further measurements will follow 

 Subjects: 
 
 Distributed, Parallel, and Cluster Computing (cs.DC) 

 Cite as: 
 arXiv:2609.37693 [cs.DC] 

 (or 
 arXiv:2609.37693v1 [cs.DC] for this version)

 https://doi.org/10.48550/arXiv.2609.37693 

 Focus to learn more 

 arXiv-issued DOI via DataCite

 Submission history
 From: Pratyai Mazumder [ view email ] 
 [v1] 
 Tue, 29 Sep 2026 14:36:16 UTC (508 KB)

 Full-text links: 
 Access Paper:

View a PDF of the paper titled FP64 Is All You Want, INT8 Is All You Need, FP4/6/8 Is All You Have, by Pratyai Mazumder and 2 other authors
 View PDF 
 HTML (experimental) 
 TeX Source

 view license 

 Additional Features

 Audio Summary 

 Current browse context:

 cs.DC

 < prev 
 
   |   
 next > 

 new 
 | 
 recent 
 | 2026-09 

 Change to browse by:
 
 cs 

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

 Major funding support from

 (opens in new tab) 

 (opens in new tab) 

 (opens in new tab)
