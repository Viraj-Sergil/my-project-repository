import pandas as pd
import matplotlib.pyplot as plt

def classify_aqi(aqi):
    if aqi <= 50: return "Good"
    elif aqi <= 100: return "Satisfactory"
    elif aqi <= 200: return "Moderate"
    elif aqi <= 300: return "Poor"
    return "Very Poor"

def main():
    df = pd.read_csv("aqi_records.csv")
    df["Date"] = pd.to_datetime(df["Date"])
    df["Category"] = df["AQI"].apply(classify_aqi)
    df["7D_Rolling_AQI"] = df["AQI"].rolling(window=7, min_periods=1).mean().round(1)

    print("=== Daily AQI Analysis Summary ===")
    print(f"Average AQI : {df['AQI'].mean():.1f}")
    print(f"Max AQI     : {df['AQI'].max()}")
    print(f"Min AQI     : {df['AQI'].min()}")

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(df["Date"], df["AQI"], marker="o", markersize=4, color="#3B6998", alpha=0.75, label="Daily AQI")
    ax.plot(df["Date"], df["7D_Rolling_AQI"], color="#E63946", linewidth=2.2, label="7-Day Moving Avg")
    ax.axhline(100, color="#2A9D8F", linestyle="--", linewidth=1, label="Satisfactory (100)")
    ax.axhline(200, color="#F4A261", linestyle="--", linewidth=1, label="Moderate (200)")
    ax.set_title("Daily Air Quality Index (AQI) Trend")
    ax.set_xlabel("Date")
    ax.set_ylabel("AQI")
    ax.legend()
    fig.autofmt_xdate()
    fig.tight_layout()
    plt.savefig("output_chart.png", dpi=150)
    plt.close()

if __name__ == "__main__":
    main()
