print("Kathiravan-24BADO57")
import numpy as np
import pandas as pd
print("Q1 Rolling Sensor Analysis")
sensor = np.array([22.1, 22.5, 23.0, 24.8, 25.1, 26.0, 27.5, 28.0])
sensor_series = pd.Series(sensor)
rolling_mean = sensor_series.rolling(3).mean()
rolling_std = sensor_series.rolling(3).std()
threshold = 1.5 * rolling_std
anomalies = sensor_series[abs(sensor_series - rolling_mean) > threshold]
print("Rolling Mean:\n", rolling_mean)
print("Rolling Standard Deviation:\n", rolling_std)
print("Anomalies:\n", anomalies)