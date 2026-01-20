import pandas as pd

# Sample raw financial data

data = {
    "Date": ["2024-01-10", "2024-01-20", "2024-02-05", "2024-03-15"],
    "Revenue": [40000, 40000, 62000, 70000],
    "Expense": [15000, 15000, 24000, 23000]
}

df = pd.DataFrame(data)

# Convert date and extract month

df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.to_period("M").astype(str)

# Monthly aggregation

summary = df.groupby("Month").agg(
    Total_Revenue=("Revenue", "sum"),
    Total_Expense=("Expense", "sum")
).reset_index()

# Profit calculation

summary["Net_Profit"] = summary["Total_Revenue"] - summary["Total_Expense"]

# Save processed data

summary.to_excel("data/processed_financial_data.xlsx", index=False)

print("Processed financial data generated successfully")
