import pandas as pd
from pathlib import Path

# Locate project directory
PROJECT_DIR = Path(__file__).resolve().parent
DATA_FILE = PROJECT_DIR / "data" / "processed" / "clean_performance.csv"

def recommend_funds(risk_appetite, performance_data):
    risk_appetite = risk_appetite.strip().title()

    valid_risks = ["Low", "Moderate", "High"]

    if risk_appetite not in valid_risks:
        print("Invalid risk appetite. Choose Low, Moderate, or High.")
        return pd.DataFrame()

    recommendations = (
        performance_data[
            performance_data["risk_grade"] == risk_appetite
        ]
        .dropna(subset=["sharpe_ratio"])
        .sort_values("sharpe_ratio", ascending=False)
        .head(3)
    )

    return recommendations[
        ["scheme_name", "fund_house", "risk_grade", "sharpe_ratio"]
    ].reset_index(drop=True)


def main():
    performance = pd.read_csv(DATA_FILE)

    print("\nMUTUAL FUND RECOMMENDER")
    print("-----------------------")
    print("Available risk appetites: Low, Moderate, High")

    risk = input("\nEnter your risk appetite: ")

    recommendations = recommend_funds(risk, performance)

    if not recommendations.empty:
        print(f"\nTOP 3 RECOMMENDED FUNDS FOR {risk.upper()} RISK")
        print(recommendations.to_string(index=False))


if __name__ == "__main__":
    main()
