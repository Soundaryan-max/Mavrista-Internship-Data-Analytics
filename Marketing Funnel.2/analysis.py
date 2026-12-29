import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

df = pd.read_csv("dataset.csv")

stages = {
    "Ad Clicks": df["Ad_Clicks"].sum(),
    "Landing Visits": df["Landing_Visits"].sum(),
    "Signups": df["Signups"].sum(),
    "Purchases": df["Purchases"].sum()
}

print("\nMARKETING FUNNEL ANALYSIS")
print("-------------------------")

names = list(stages.keys())
values = list(stages.values())

drop_rates = []

for i in range(len(values) - 1):

    rate = (values[i + 1] / values[i] * 100) if values[i] else 0
    drop = 100 - rate

    print(names[i], "to", names[i + 1])
    print("Conversion Rate:", round(rate, 2), "%")
    print("Drop-off Rate:", round(drop, 2), "%")
    print()

    drop_rates.append(drop)

largest = drop_rates.index(max(drop_rates))

print("Largest Drop-off:",
      names[largest], "to", names[largest + 1])


plt.figure(figsize=(10, 5))
plt.bar(names, values, color=["purple", "blue", "orange", "red"])

plt.title("Marketing Funnel Analysis")
plt.xlabel("Funnel Stages")
plt.ylabel("Number of Users")
plt.xticks(rotation=15)
plt.tight_layout()


plt.savefig("funnel_chart.png", dpi=300)
plt.close()

print("\nFunnel chart saved successfully!")

print("\nCHANNEL-WISE CONVERSION")
print("-----------------------")

for index, row in df.iterrows():

    conversion = (
        row["Purchases"] / row["Ad_Clicks"] * 100
        if row["Ad_Clicks"] else 0
    )

    print(row["Channel"])
    print("Conversion Rate:", round(conversion, 2), "%")
    
print("--- RECOMMENDATIONS ---")
print("1. Improve the signup process.")
print("2. Provide better offers to increase purchases.")
print("3. Improve the landing page.")
print("4. Focus on converting signups into purchases.")
print("5. Monitor marketing channels regularly.")

print("\nAnalysis Completed Successfully!")