import pandas as pd

# Option 1: Raw string (recommended for Windows paths)
df = pd.read_csv(r"D:\CODEAD\TPU\File Handling\thyroid_dataset.csv")

# Option 2: Forward slashes (also works natively on Windows)
# df = pd.read_csv("D:/CODEAD/TPU/File Handling/thyroid_dataset.csv")

print(df.head())