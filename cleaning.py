import pandas as pd

# Load dataset
data = pd.read_csv("data.csv")

print("Original Data:")
print(data)

# Validate required columns
required_columns = [
    "Sample",
    "Bacteria",
    "Count",
    "PD_L1_Status"
]

for column in required_columns:
    if column not in data.columns:
        raise ValueError(f"Missing column: {column}")

# Clean sample and bacteria names
data["Sample"] = data["Sample"].astype("string").str.strip()
data["Bacteria"] = data["Bacteria"].astype("string").str.strip()

# Convert microbial counts to numeric
data["Count"] = pd.to_numeric(
    data["Count"], errors="coerce"
)

# Standardize PD-L1 status
data["PD_L1_Status"] = (
    data["PD_L1_Status"]
    .fillna("")
    .astype("string")
    .str.strip()
    .str.lower()
)

status_mapping = {
    "positive": "Positive",
    "pd-l1 positive": "Positive",
    "negative": "Negative",
    "pd-l1 negative": "Negative",
    "unknown": "Unknown",
    "": "Unknown"
}

invalid_status = ~data["PD_L1_Status"].isin(status_mapping)

if invalid_status.any():
    raise ValueError(
        "Invalid PD-L1 labels found. "
        "Use Positive, Negative, or Unknown."
    )

data["PD_L1_Status"] = data["PD_L1_Status"].map(
    status_mapping
)

# Remove rows missing essential microbiome information
clean_data = data.dropna(
    subset=["Sample", "Bacteria", "Count"]
).copy()

# Save cleaned dataset
clean_data.to_csv(
    "cleaned_data.csv",
    index=False
)

print("\nCleaned Data:")
print(clean_data)

# Display PD-L1 status distribution
print("\nPD-L1 Status Distribution:")
print(clean_data["PD_L1_Status"].value_counts())

# Compare bacterial counts by PD-L1 status
known_status = clean_data[
    clean_data["PD_L1_Status"].isin(
        ["Positive", "Negative"]
    )
]

if not known_status.empty:

    summary = (
        known_status
        .groupby(["PD_L1_Status", "Bacteria"])["Count"]
        .mean()
        .reset_index()
    )

    summary.rename(
        columns={"Count": "Mean_Count"},
        inplace=True
    )

    summary.to_csv(
        "pd_l1_microbiome_summary.csv",
        index=False
    )

    print("\nMicrobiome Comparison by PD-L1 Status:")
    print(summary)

else:
    print(
        "\nNo verified Positive/Negative PD-L1 labels available."
    )
    print(
        "Add actual clinical metadata before performing comparisons."
    )
