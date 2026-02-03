import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("weather.csv")

# Convert date column to datetime
df["date"] = pd.to_datetime(df["date"])

# Show data
print(df)

# Temperature trend
plt.figure(figsize=(10,5))
plt.plot(df["date"], df["temp"], marker="o")
plt.title("Daily Temperature Trend - Hyderabad")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()

# Rainfall bar chart
plt.figure(figsize=(6,4))
plt.bar(df["date"], df["rainfall"])
plt.title("Daily Rainfall")
plt.xlabel("Date")
plt.ylabel("Rainfall (mm)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Summary statistics
print("\nAverage Temperature:", df["temp"].mean())
print("Maximum Temperature:", df["temp"].max())
print("Minimum Temperature:", df["temp"].min())
print("Total Rainfall:", df["rainfall"].sum())

plt.figure(figsize=(6,4))
plt.scatter(df["temp"], df["humidity"])
plt.title("Temperature vs Humidity")
plt.xlabel("Temperature (°C)")
plt.ylabel("Humidity (%)")
plt.grid(True)
plt.tight_layout()
plt.show()


# Monthly analysis
df["month"] = df["date"].dt.month

monthly_avg_temp = df.groupby("month")["temp"].mean()

plt.figure(figsize=(6,4))
monthly_avg_temp.plot(kind="bar")
plt.title("Average Monthly Temperature")
plt.xlabel("Month")
plt.ylabel("Temperature (°C)")
plt.tight_layout()
plt.show()


# -------------------------------
# Pie Chart: Rainy vs Non-Rainy Days
# -------------------------------

rainy_days = (df["rainfall"] > 0).sum()
non_rainy_days = (df["rainfall"] == 0).sum()

labels = ["Rainy Days", "Non-Rainy Days"]
sizes = [rainy_days, non_rainy_days]

plt.figure(figsize=(5,5))
plt.pie(sizes, labels=labels, autopct="%1.1f%%", startangle=90)
plt.title("Rainy vs Non-Rainy Days Distribution")
plt.tight_layout()
plt.show()
