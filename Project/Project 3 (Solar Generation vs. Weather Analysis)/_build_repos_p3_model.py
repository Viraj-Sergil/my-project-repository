import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def main():
    df = pd.read_csv("solar_weather_log.csv")
    x = df["Solar_Irradiance_kWh_m2"].to_numpy()
    y = df["Solar_Generation_kWh"].to_numpy()

    slope, intercept = np.polyfit(x, y, 1)
    y_pred = slope * x + intercept
    corr = np.corrcoef(x, y)[0, 1]
    mae = np.mean(np.abs(y - y_pred))

    print("=== Solar Generation vs. Weather Model ===")
    print(f"Total Generation : {y.sum():.2f} kWh")
    print(f"Correlation      : {corr:.3f}")
    print(f"Linear Fit       : {slope:.2f} * Irradiance + {intercept:.2f}")
    print(f"Model MAE        : {mae:.2f} kWh")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))
    ax1.scatter(x, y, color="#2A9D8F", alpha=0.8, label="Observed Days")
    x_line = np.linspace(x.min(), x.max(), 100)
    ax1.plot(x_line, slope * x_line + intercept, color="#E76F51", linewidth=2, label="Linear Fit")
    ax1.set_title("Irradiance vs. Solar Generation")
    ax1.set_xlabel("Solar Irradiance (kWh/m²/day)")
    ax1.set_ylabel("Generation (kWh)")
    ax1.legend()

    dates = pd.to_datetime(df["Date"])
    ax2.plot(dates, y, marker="o", markersize=4, color="#264653", label="Daily Generation (kWh)")
    ax2.set_title("Daily Solar Generation Over Time")
    ax2.set_xlabel("Date")
    ax2.set_ylabel("Generation (kWh)")
    ax2.tick_params(axis="x", rotation=30)
    ax2.legend()

    fig.tight_layout()
    plt.savefig("output_chart.png", dpi=150)
    plt.close()

if __name__ == "__main__":
    main()
