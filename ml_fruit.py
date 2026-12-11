
from sklearn.tree import DecisionTreeClassifier

# Training examples: (weight in grams, width in cm)
train = [
    ((150, 7.0), "apple"),
    ((170, 7.4), "apple"),
    ((140, 6.8), "apple"),
    ((110, 4.0), "banana"),
    ((120, 3.8), "banana"),
    ((105, 4.2), "banana"),
]

# Separate features and labels
X_train = [features for features, label in train]
y_train = [label for features, label in train]

# Create Decision Tree model
model = DecisionTreeClassifier(random_state=42)

# Train the model
model.fit(X_train, y_train)

# Test examples
test = [
    ((160, 7.2), "apple"),
    ((115, 3.9), "banana"),
    ((135, 4.1), "banana")
]

correct = 0

for features, real in test:
    guess = model.predict([features])[0]

    correct += guess == real

    print(features, "guess:", guess, "| real:", real)

# Calculate accuracy
accuracy = model.score(
    [features for features, label in test],
    [label for features, label in test]
)

print("Score:", correct, "of", len(test))
print("Accuracy:", accuracy * 100, "%")
