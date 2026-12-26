# Iris Species Predictor

A small machine learning app that predicts an iris flower's species from four measurements.

## Run

    pip install -r requirements.txt
    python app.py

## How it works
A Scikit-learn decision tree (depth 3) is trained on the 150-row Iris dataset. The app rejects text and measurements outside the dataset's range.

## Example
Input 5.1, 3.5, 1.4, 0.2 gives: setosa.

## Results
The same model settings scored 96.7% (29 of 30) on a held-out test set in my Module 04 notebook. The app itself trains on all 150 rows.

## Limitations
- Only knows three species and will name one of them for any in-range input.
- The percentage is the share of training flowers in the tree's leaf, not a guarantee.

## AI assistance
Built with help from an AI assistant (Claude).
