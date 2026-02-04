print("Kathiravan-24BAD057")
import pandas as pd
print("Q5 Student Performance Analysis")
data = {
    "Student": ["A", "B", "C", "D", "E"],
    "Math": [78, 85, 67, 90, 72],
    "Physics": [74, 88, 69, 92, 70],
    "Attendance": [82, 90, 76, 95, 80]
}
df = pd.DataFrame(data)
df["Average"] = df[["Math", "Physics", "Attendance"]].mean(axis=1)
def grade(avg):
    if avg >= 85:
        return "A"
    elif avg >= 70:
        return "B"
    else:
        return "C"
df["Grade"] = df["Average"].apply(grade)
top_student = df.loc[df["Average"].idxmax()]
print(df)
print("Top Performer:\n", top_student)