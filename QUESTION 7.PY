print("Kathiravan-24BAD057")
import pandas as pd
print("Q7 Data Leakage Detection")
train = pd.DataFrame({
    "id": [1, 2, 3, 4],
    "score": [65, 70, 80, 90],
    "result": [0, 0, 1, 1]
})
test = pd.DataFrame({
    "id": [3, 5],
    "score": [80, 75],
    "result": [1, 0]
})
overlap = pd.merge(train, test, on="id")
leakage_percentage = (len(overlap) / len(test)) * 100
print("Overlapping Records:\n", overlap)
print("Leakage Percentage:", leakage_percentage)
print("Leakage Column: result")