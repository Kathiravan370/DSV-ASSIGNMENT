print("Kathiravan-24BAD057")
import pandas as pd
import matplotlib.pyplot as plt
print("Q10 Correlation Heatmap")
df = pd.DataFrame({
    "Temp": [30, 32, 34, 36, 38],
    "Humidity": [70, 65, 60, 55, 50],
    "Pressure": [1012, 1010, 1008, 1006, 1004]
})
corr_matrix = df.corr()
plt.imshow(corr_matrix)
plt.colorbar()
plt.xticks(range(len(corr_matrix.columns)), corr_matrix.columns)
plt.yticks(range(len(corr_matrix.columns)), corr_matrix.columns)
plt.title("Correlation Heatmap")
plt.show()