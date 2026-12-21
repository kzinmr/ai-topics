# When Does Data Mixing Superscale?

- **URL**: https://arxiv.org/abs/2612.21025
- **arXiv**: 2612.21025 [cs.LG] (also cs.AI, math.ST, stat.ML)
- **Authors**: Tzu-Bin Chen, Judah Goldfeder, Maojiang Su, Han Liu, Jerry Yao-Chieh Hu
- **Submitted**: 13 Dec 2026 (v1)
- **Shared by**: @gm8xx8 (2026-12-16)
- **Tweet**: "the next equalizer is not model architecture, but mastery over data behavior. source complementarity can improve the scaling exponent, not just the prefactor."

## Abstract

We study when and how data mixing saves data budget, i.e., *superscaling* — less mixed data gives a better learning limit than single-source data. We characterize the gains and limits of superscaling through Gaussian linear regression.

(i) We show sources with identical standalone learning curves give different mixing gains when their task-relevant information overlaps differently.

(ii) We show poor source combinations slow averaged learning under random acquisition, despite faster learning for almost every fixed set. Adding independent sources removes this slowdown, while even optimal reallocation of existing sources does not.

(iii) We show even zero-density gaps in complementarity prevent the optimal mixed minimax scaling, and establish sharp conditions for attaining it.

We extend all these results to self-supervised learning. Numerical experiments corroborate our theory.

## Notes

- Theoretical paper using Gaussian linear regression as the analysis vehicle for data-mixing scaling behavior.
- Core claim: source *complementarity* (how task-relevant information overlaps across sources) is what determines whether mixing yields a better *scaling exponent* (not just a better constant/prefactor).
- Introduces the term **superscaling**: mixing data reduces the data budget needed to reach a given learning limit versus any single source.
- Code released (link on the arXiv abstract page).
- gm8xx8's framing elevates data behavior / data curation over model architecture as the next scaling lever.
