import torch
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("=" * 60)
print(" AgroVision AI - PyTorch Dataset Processing ")
print("=" * 60)

data = {
    "Moisture": np.random.randint(40,90,100),
    "Temperature": np.random.randint(20,40,100),
    "Disease": np.random.randint(0,2,100)
}

df = pd.DataFrame(data)

print("\nCrop Dataset Preview:\n")
print(df.head())

x = torch.tensor(df["Moisture"].values, dtype=torch.float32)
y = torch.tensor(df["Temperature"].values, dtype=torch.float32)

print("\nPyTorch Tensor Shapes:")
print("Moisture Tensor:", x.shape)
print("Temperature Tensor:", y.shape)

plt.figure(figsize=(6,4))

plt.scatter(df["Moisture"], df["Temperature"])

plt.xlabel("Moisture")
plt.ylabel("Temperature")
plt.title("AgroVision Crop Monitoring Dataset")

plt.show()

print("\n[SUCCESS] Dataset visualization completed")