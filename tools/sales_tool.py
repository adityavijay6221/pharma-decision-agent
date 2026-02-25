from unittest import result

import pandas as pd

def analyze_sales_data(region: str):
    df = pd.read_csv("data/sales_data.csv")

    region_df = df[df["Region"] == region].copy()

    # Score calculation
    region_df["DemandScore"] = (
        region_df["Growth"] * 0.5 +
        (region_df["Sales"] / region_df["Sales"].max()) * 0.3 +
        (1 - region_df["Stock"] / region_df["Stock"].max()) * 0.2
    )

    # Sort by demand score
    top_skus = region_df.sort_values("DemandScore", ascending=False).head(3)

    # Risk flags
    risk_items = region_df[
        (region_df["ExpiryRisk"] == "High") |
        (region_df["Growth"] < 0)
    ]

    return {
        "top_skus": top_skus.to_dict(orient="records"),
        "risk_items": risk_items.to_dict(orient="records")
    }
if __name__ == "__main__":
    region = "Delhi NCR"
    result = analyze_sales_data(region)

    print("\n=== TOP SKUs ===")
    for item in result["top_skus"]:
        print(f"{item['SKU']}: Demand Score = {item['DemandScore']:.2f}")

    print("\n=== RISK ITEMS ===")
    for item in result["risk_items"]:
        print(f"{item['SKU']}: Growth = {item['Growth']}, Expiry Risk = {item['ExpiryRisk']}")    