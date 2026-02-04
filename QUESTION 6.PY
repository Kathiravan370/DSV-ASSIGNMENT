print("Kathiravan-24BAD057")
import numpy as np
import pandas as pd
print("Q6 Time Series Feature Engineering")
timestamps = pd.date_range("2024-01-01", periods=10, freq="6H")
values = [12, 18, 20, 22, 19, 15, 14, 17, 21, 23]
ts_df = pd.DataFrame({"Timestamp": timestamps, "Value": values})
ts_df["Hour"] = ts_df["Timestamp"].dt.hour
ts_df["Day"] = ts_df["Timestamp"].dt.day
ts_df["Hour_sin"] = np.sin(2 * np.pi * ts_df["Hour"] / 24)
ts_df["Hour_cos"] = np.cos(2 * np.pi * ts_df["Hour"] / 24)
peak_hour = ts_df.loc[ts_df["Value"].idxmax(), "Hour"]
print(ts_df)
print("Peak Activity Hour:", peak_hour)