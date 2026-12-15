import pandas as pd
import matplotlib.pyplot as plt

def main():
    df = pd.read_csv("energy_log.csv")
    df["CO2_Emissions_kg"] = (df["Electricity_kWh"] * df["Emission_Factor_kg_per_kWh"]).round(2)

    total_kwh = df["Electricity_kWh"].sum()
    total_co2 = df["CO2_Emissions_kg"].sum()
    peak_row = df.loc[df["CO2_Emissions_kg"].idxmax()]

    print("=== Monthly Electricity & Carbon Summary ===")
    print(f"Total Electricity Used : {total_kwh:.1f} kWh")
    print(f"Total CO2 Emissions    : {total_co2:.2f} kg CO2")
    print(f"Peak Month             : {peak_row['Month']} ({peak_row['CO2_Emissions_kg']:.2f} kg CO2)")

    fig, ax1 = plt.subplots(figsize=(10, 5))
    ax1.bar(df["Month"], df["Electricity_kWh"], color="#4C8C74", alpha=0.85, label="Electricity (kWh)")
    ax1.set_xlabel("Month")
    ax1.set_ylabel("Electricity Consumption (kWh)", color="#2E5A48")
    ax1.tick_params(axis="y", labelcolor="#2E5A48")

    ax2 = ax1.twinx()
    ax2.plot(df["Month"], df["CO2_Emissions_kg"], color="#D95F02", marker="o", linewidth=2, label="CO2 Emissions (kg)")
    ax2.set_ylabel("Estimated CO2 Emissions (kg)", color="#B34700")
    ax2.tick_params(axis="y", labelcolor="#B34700")

    plt.title("Monthly Electricity Consumption & CO2 Emissions")
    fig.tight_layout()
    plt.savefig("output_chart.png", dpi=150)
    plt.close()

if __name__ == "__main__":
    main()
