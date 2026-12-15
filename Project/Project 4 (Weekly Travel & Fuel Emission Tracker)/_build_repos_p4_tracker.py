import pandas as pd
import matplotlib.pyplot as plt

def main():
    df = pd.read_csv("commute_log.csv")
    weekly_co2 = df.groupby("Week", sort=False)["CO2_kg"].sum()
    mode_co2 = df.groupby("Mode")["CO2_kg"].sum().sort_values(ascending=False)

    print("=== Weekly Travel & Fuel Emission Summary ===")
    print(f"Total Distance : {df['Distance_km'].sum():.1f} km")
    print(f"Total Fuel     : {df['Fuel_Liters'].sum():.2f} L")
    print(f"Total CO2      : {df['CO2_kg'].sum():.2f} kg")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.5))
    weekly_co2.plot(kind="bar", ax=ax1, color="#457B9D")
    ax1.set_title("Weekly CO2 Emissions")
    ax1.set_ylabel("CO2 Emissions (kg)")
    ax1.set_xlabel("Week")
    ax1.tick_params(axis="x", rotation=0)

    mode_co2.plot(kind="barh", ax=ax2, color="#E76F51")
    ax2.set_title("Total CO2 by Travel Mode")
    ax2.set_xlabel("CO2 Emissions (kg)")
    ax2.set_ylabel("Mode")

    fig.tight_layout()
    plt.savefig("output_chart.png", dpi=150)
    plt.close()

if __name__ == "__main__":
    main()
