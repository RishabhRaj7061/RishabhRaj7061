# Model Evaluation

- Pick the metric that matches the cost of being wrong, before training.
- Always compare against a dumb baseline: mean, median, or last value.
- Report the test set size alongside the score; small samples swing wildly.
- Look at worst predictions individually, not only averages.

A model that wins by a margin smaller than the noise has not really won.
