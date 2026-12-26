"""Iris species predictor: enter four measurements, get a prediction."""
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier

iris = load_iris()
model = DecisionTreeClassifier(max_depth=3, random_state=42).fit(iris.data, iris.target)


def predict(values):
    """Return (species, confidence) for four measurements in cm."""
    low, high = iris.data.min(axis=0), iris.data.max(axis=0)
    for name, v, lo, hi in zip(iris.feature_names, values, low, high):
        if not lo <= v <= hi:
            raise ValueError(f"{name} must be between {lo} and {hi}")
    probs = model.predict_proba([values])[0]
    best = probs.argmax()
    return str(iris.target_names[best]), float(probs[best])


def main():
    print("Iris Species Predictor (type q to quit)")
    while True:
        values = []
        for name in iris.feature_names:
            while True:
                text = input(f"{name}: ").strip()
                if text.lower() == "q":
                    return
                try:
                    values.append(float(text))
                    break
                except ValueError:
                    print("Please enter a number.")
        try:
            species, confidence = predict(values)
            print(f"Prediction: {species} (leaf purity {confidence:.0%})\n")
        except ValueError as e:
            print(f"Error: {e}\n")


if __name__ == "__main__":
    main()
