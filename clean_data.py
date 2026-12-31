import pandas as pd

# Load dataset using semicolon separator
df = pd.read_csv("data/e-shop clothing 2008.csv", sep=";")

print("Original shape:", df.shape)

# Remove duplicate records
df = df.drop_duplicates()

# Handle missing values
for column in df.columns:
    if df[column].isnull().any():
        if pd.api.types.is_numeric_dtype(df[column]):
            df[column] = df[column].fillna(df[column].median())
        else:
            df[column] = df[column].fillna(df[column].mode()[0])

# Create date column
df["date"] = pd.to_datetime(
    df[["year", "month", "day"]]
)

# Save cleaned dataset
df.to_csv("data/cleaned_data.csv", index=False)

print("Cleaned shape:", df.shape)
print("Missing values:", df.isnull().sum().sum())
print("Cleaning completed successfully!")