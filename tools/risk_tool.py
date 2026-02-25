from tools.sales_tool import analyze_sales_data


def generate_risk_summary(top_skus, risk_items):
    risks = []
    tradeoffs = []

    for item in risk_items:
        risks.append(
            f"{item['SKU']} has declining growth ({item['Growth']}) "
            f"and expiry risk ({item['ExpiryRisk']})."
        )

    for item in top_skus:
        if item["Stock"] > 5000:
            tradeoffs.append(
                f"{item['SKU']} has good growth but high stock levels."
            )

    return {
        "risks": risks,
        "tradeoffs": tradeoffs
    }
    
if __name__ == "__main__":
    region = "Delhi NCR"

    sales_data = analyze_sales_data(region) # Will return top SKUs and risk items for the region in the form of a dictionary

    result = generate_risk_summary( # Will generate risk and tradeoff summary based on the sales data
        sales_data["top_skus"], # sales_data is a dictionary with keys "top_skus" and "risk_items" and values as lists of dictionaries containing the relevant data
        sales_data["risk_items"] 
    )

    print("\n=== RISKS ===")
    for r in result["risks"]:
        print("-", r)

    print("\n=== TRADEOFFS ===")
    for t in result["tradeoffs"]:
        print("-", t)
     