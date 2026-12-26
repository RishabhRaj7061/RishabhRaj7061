# Train, Validation, Test

- Training data fits the model.
- Validation data chooses hyperparameters and early stopping.
- Test data is touched once, at the end, for the reported score.

Using the test set repeatedly for decisions silently overfits to it. With little data, cross-validation on the training portion replaces a separate validation split.
