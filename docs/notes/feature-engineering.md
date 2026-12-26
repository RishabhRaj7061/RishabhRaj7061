# Feature Engineering

Good features encode domain knowledge the model cannot invent:

- Ratios: price per square foot, rooms per person.
- Age from a year: current year minus year built.
- Aggregates: mean price by neighbourhood, computed on training data only.
- Date parts: month, weekday, is-weekend.

Every engineered feature must be computable at prediction time, or it is leakage.
