from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

project = Path(__file__).resolve().parent.parent
charts = project / "Visualizations"
charts.mkdir(exist_ok=True)

df = pd.read_csv(project / "Dataset" / "hotels_cleaned.csv", parse_dates=["Arrival Date"])
df["Revenue"] = df["ADR"] * df["Nights"]
stayed = df[df["Cancelled"] == 0]

def save(data, kind, title, ylabel, filename):
    plt.figure(figsize=(10, 5))
    data.plot(kind=kind)
    plt.title(title)
    plt.xlabel("")
    plt.ylabel(ylabel)
    plt.tight_layout()
    plt.savefig(charts / filename, dpi=150)
    plt.close()
    print(f"\n--- {title} ---")
    print(data.round(2).to_string())

# 1. Bookings by hotel
save(df["Hotel"].value_counts(), "bar", "Bookings by Hotel Type",
     "Bookings", "1_bookings_by_hotel.png")

# 2. Cancellation rate by lead time
df["Lead Group"] = pd.cut(df["Lead Time"], bins=[-1, 0, 7, 30, 90, 180, np.inf],
    labels=["0 days", "1-7", "8-30", "31-90", "91-180", "Over 180"])
save(df.groupby("Lead Group", observed=True)["Cancelled"].mean() * 100, "bar",
     "Cancellation Rate by Lead Time", "Cancellation rate (%)", "2_cancellation_by_lead_time.png")

# 3. Revenue by month (non-cancelled bookings)
monthly = stayed.groupby(stayed["Arrival Date"].dt.to_period("M"))["Revenue"].sum()
save(monthly, "line", "Monthly Revenue", "Revenue", "3_monthly_revenue.png")

# 4. Bookings by market segment
save(df["Market Segment"].value_counts(), "bar", "Bookings by Market Segment",
     "Bookings", "4_bookings_by_segment.png")

# 5. Average daily rate by hotel
save(df.groupby("Hotel")["ADR"].mean(), "bar", "Average Daily Rate by Hotel",
     "ADR", "5_adr_by_hotel.png")

# Extra figures for insights
print("\n--- Revenue check ---")
print("All bookings:", round(df["Revenue"].sum(), 2))
print("Non-cancelled only:", round(stayed["Revenue"].sum(), 2))
print("\n--- Revenue by hotel (non-cancelled) ---")
print(stayed.groupby("Hotel")["Revenue"].sum().round(2).to_string())
print("\n--- Cancellation rate by hotel (%) ---")
print((df.groupby("Hotel")["Cancelled"].mean() * 100).round(2).to_string())
print("\n--- Cancellation rate by segment (%) ---")
print((df.groupby("Market Segment")["Cancelled"].mean() * 100).round(2).to_string())