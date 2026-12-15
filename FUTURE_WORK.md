# Proposed interactive agent evaluation

This is future work complementary to the existing exploratory threat-model study. It does not alter the paper, reference labels or reported results.

1. Define a reproducible multi-step task environment with constrained tools and independently checkable outcomes.
2. Add changing environments, delayed tool responses and hidden holdout cases; classify task, tool, environment and evaluator failures separately.
3. Compare deterministic outcome checks with language-model judges using a fixed protocol, blinded samples and documented uncertainty.
4. Study whether evaluator choice and noisy feedback change measured success; publish negative results, exclusions, sampling methods and reproducible aggregate evidence.
5. Reuse the separate secure agent runtime for bounded execution where suitable, while stating the actual isolation and data-publication boundaries.

These are proposed experiments; no benchmark results or independent human validation are claimed.
