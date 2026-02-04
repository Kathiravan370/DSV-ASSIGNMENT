print("Kathiravan-24BAD057")
import numpy as np
import pandas as pd
print("Q8 Memory Optimization")
df = pd.DataFrame({
    "A": np.random.randint(0, 1000, 10000),
    "B": np.random.rand(10000),
    "C": ["category"] * 10000
})
before_memory = df.memory_usage(deep=True).sum()
df["A"] = df["A"].astype("int16")
df["B"] = df["B"].astype("float32")
df["C"] = df["C"].astype("category")
after_memory = df.memory_usage(deep=True).sum()
print("Memory Before Optimization:", before_memory)
print("Memory After Optimization:", after_memory)