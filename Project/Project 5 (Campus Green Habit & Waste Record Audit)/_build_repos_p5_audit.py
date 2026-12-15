import pandas as pd
import matplotlib.pyplot as plt

def main():
    df = pd.read_csv("green_audit_log.csv")
    df["Total_Waste_kg"] = df["Organic_Waste_kg"] + df["Recyclable_Waste_kg"] + df["Landfill_Waste_kg"]
    df["Diversion_Rate_Pct"] = (
        (df["Organic_Waste_kg"] + df["Recyclable_Waste_kg"]) / df["Total_Waste_kg"] * 100
    ).round(1)

    zone_summary = df.groupby("Zone")[["Organic_Waste_kg", "Recyclable_Waste_kg", "Landfill_Waste_kg"]].sum()
    print("=== Campus Green Habit & Waste Audit Summary ===")
    print(f"Total Waste Audited     : {df['Total_Waste_kg'].sum():.1f} kg")
    print(f"Avg Waste Diversion Rate: {df['Diversion_Rate_Pct'].mean():.1f}%")
    print(f"Avg Green Habit Score   : {df['Green_Habit_Score_Pct'].mean():.1f}%")

    ax = zone_summary.plot(kind="bar", stacked=True, figsize=(10, 5), color=["#2A9D8F", "#4EA8DE", "#E9C46A"])
    ax.set_title("Cumulative Campus Waste Composition by Zone")
    ax.set_ylabel("Waste (kg)")
    ax.set_xlabel("Campus Zone")
    ax.tick_params(axis="x", rotation=15)
    plt.tight_layout()
    plt.savefig("output_chart.png", dpi=150)
    plt.close()

if __name__ == "__main__":
    main()
