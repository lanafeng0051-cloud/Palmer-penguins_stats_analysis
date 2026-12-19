import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings(“ignore”)
sns.set_theme(style=“whitegrid”)

# Load data
url = “https://raw.githubusercontent.com/allisonhorst/palmerpenguins/main/inst/extdata/penguins.csv”
df = pd.read_csv(url)
print(df.head())

# Observations and variables
print(“\nObservations:”, df.shape[0])
print(“Variables:”, df.shape[1])
df.info()

# Species
print(“\nSpecies counts:\n”, df[“species”].value_counts())
print(“\nSpecies by island:\n”, pd.crosstab(df[“species”], df[“island”]))

# Missing values
print(“\nMissing values:\n”, df.isnull().sum())

# Duplicates
print(“\nDuplicate rows:”, df.duplicated().sum())

# Remove missing values
df_clean = df.dropna().reset_index(drop=True)
print(“\nRows before:”, len(df), “| Rows after:”, len(df_clean))



