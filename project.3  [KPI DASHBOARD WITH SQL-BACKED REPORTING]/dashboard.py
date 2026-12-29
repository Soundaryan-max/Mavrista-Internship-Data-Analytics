import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap

# DATABASE CONNECTION
conn = sqlite3.connect("sales.db")

# 1. DAILY ACTIVE USERS
dau = pd.read_sql_query("""
SELECT activity_date,
COUNT(DISTINCT customer_id) AS users
FROM activity
GROUP BY activity_date
ORDER BY activity_date
""", conn)

# 2. DAILY AVERAGE ORDER VALUE
aov = pd.read_sql_query("""
SELECT order_date,
ROUND(AVG(order_value), 2) AS aov
FROM orders
GROUP BY order_date
ORDER BY order_date
""", conn)

# 3. CUSTOMER CHURN RATE
churn = pd.read_sql_query("""
SELECT ROUND(
100.0 * SUM(
CASE WHEN status = 'Inactive' THEN 1 ELSE 0 END
) / COUNT(*), 2) AS churn_rate
FROM customers
""", conn)

# 4. ON-TIME DELIVERY RATE
delivery = pd.read_sql_query("""
SELECT ROUND(
100.0 * SUM(
CASE WHEN delivered_date <= promised_date
THEN 1 ELSE 0 END
) / COUNT(*), 2) AS on_time
FROM deliveries
""", conn)

# 5. MONTHLY SALES TREND
monthly_sales = pd.read_sql_query("""
SELECT strftime('%Y-%m', order_date) AS month,
ROUND(SUM(order_value), 2) AS sales
FROM orders
GROUP BY month
ORDER BY month
""", conn)

# 6. MONTHLY ORDERS TREND
monthly_orders = pd.read_sql_query("""
SELECT strftime('%Y-%m', order_date) AS month,
COUNT(*) AS total_orders
FROM orders
GROUP BY month
ORDER BY month
""", conn)

conn.close()

# KPI VALUES
churn_value = churn["churn_rate"].iloc[0]
delivery_value = delivery["on_time"].iloc[0]

# COLOUR PALETTE
purple = "#8B5CF6"
pink = "#EC4899"
orange = "#F97316"
yellow = "#FACC15"
dark = "#312E50"
cyan = "#06B6D4"
green = "#10B981"

# DASHBOARD SIZE - 3 ROWS, 2 COLUMNS
fig, ax = plt.subplots(3, 2, figsize=(16, 14))

# GRADIENT BACKGROUND
gradient = np.linspace(0, 1, 256)
gradient = np.vstack((gradient, gradient))

cmap = LinearSegmentedColormap.from_list(
    "vibrant",
    ["#EDE9FE", "#FCE7F3", "#FFF1DB"]
)

fig.figimage(
    np.tile(gradient, (256, 1)),
    xo=0, yo=0,
    cmap=cmap,
    alpha=0.8,
    zorder=-1
)

fig.patch.set_facecolor("#F8F5FF")

# MAIN TITLE
fig.suptitle(
    "BUSINESS PERFORMANCE DASHBOARD",
    fontsize=22,
    fontweight="bold",
    color=dark,
    y=0.99
)

# CHART 1 - DAILY ACTIVE USERS
ax[0, 0].set_facecolor("#FFFFFF")

x1 = range(len(dau))

ax[0, 0].plot(
    x1, dau["users"],
    color=purple,
    linewidth=3,
    marker="o",
    markersize=8,
    markerfacecolor=pink,
    markeredgecolor="white"
)

ax[0, 0].fill_between(
    list(x1), dau["users"].tolist(),
    color=purple,
    alpha=0.15
)

ax[0, 0].set_xticks(list(x1))
ax[0, 0].set_xticklabels(
    dau["activity_date"],
    rotation=25
)

ax[0, 0].set_title(
    "Daily Active Users",
    color=purple,
    fontsize=14,
    fontweight="bold"
)

ax[0, 0].set_ylabel("Number of Users")
ax[0, 0].grid(alpha=0.15)

# CHART 2 - AVERAGE ORDER VALUE
ax[0, 1].set_facecolor("#FFFFFF")

x2 = range(len(aov))

ax[0, 1].plot(
    x2, aov["aov"],
    color=pink,
    linewidth=3,
    marker="D",
    markersize=8,
    markerfacecolor=orange,
    markeredgecolor="white"
)

ax[0, 1].fill_between(
    list(x2), aov["aov"].tolist(),
    color=pink,
    alpha=0.12
)

ax[0, 1].set_xticks(list(x2))
ax[0, 1].set_xticklabels(
    aov["order_date"],
    rotation=25
)

ax[0, 1].set_title(
    "Daily Average Order Value",
    color=pink,
    fontsize=14,
    fontweight="bold"
)

ax[0, 1].set_ylabel("Amount (Rs.)")
ax[0, 1].grid(alpha=0.15)

# CHART 3 - CUSTOMER CHURN
ax[1, 0].set_facecolor("#FFFFFF")

bars1 = ax[1, 0].bar(
    ["Customer Churn"],
    [churn_value],
    color=orange,
    width=0.5,
    edgecolor="white",
    linewidth=2
)

ax[1, 0].set_title(
    "Customer Churn Rate",
    color=orange,
    fontsize=14,
    fontweight="bold"
)

ax[1, 0].set_ylim(0, 100)
ax[1, 0].set_ylabel("Percentage (%)")

ax[1, 0].bar_label(
    bars1,
    fmt="%.2f%%",
    padding=6,
    fontsize=12,
    fontweight="bold",
    color=dark
)

ax[1, 0].grid(axis="y", alpha=0.15)

# CHART 4 - ON-TIME DELIVERY
ax[1, 1].set_facecolor("#FFFFFF")

bars2 = ax[1, 1].bar(
    ["On-Time Delivery"],
    [delivery_value],
    color=purple,
    width=0.5,
    edgecolor="white",
    linewidth=2
)

ax[1, 1].set_title(
    "On-Time Delivery Rate",
    color=purple,
    fontsize=14,
    fontweight="bold"
)

ax[1, 1].set_ylim(0, 100)
ax[1, 1].set_ylabel("Percentage (%)")

ax[1, 1].bar_label(
    bars2,
    fmt="%.2f%%",
    padding=6,
    fontsize=12,
    fontweight="bold",
    color=dark
)

ax[1, 1].grid(axis="y", alpha=0.15)

# CHART 5 - MONTHLY SALES TREND
ax[2, 0].set_facecolor("#FFFFFF")

x5 = range(len(monthly_sales))

ax[2, 0].plot(
    x5,
    monthly_sales["sales"],
    color=cyan,
    linewidth=3,
    marker="o",
    markersize=9,
    markerfacecolor=green,
    markeredgecolor="white"
)

ax[2, 0].fill_between(
    list(x5),
    monthly_sales["sales"].tolist(),
    color=cyan,
    alpha=0.15
)

ax[2, 0].set_xticks(list(x5))
ax[2, 0].set_xticklabels(
    monthly_sales["month"],
    rotation=25
)

ax[2, 0].set_title(
    "Monthly Sales Trend",
    color=cyan,
    fontsize=14,
    fontweight="bold"
)

ax[2, 0].set_ylabel("Total Sales (Rs.)")
ax[2, 0].grid(alpha=0.15)

# CHART 6 - MONTHLY ORDERS TREND
ax[2, 1].set_facecolor("#FFFFFF")

x6 = range(len(monthly_orders))

ax[2, 1].plot(
    x6,
    monthly_orders["total_orders"],
    color=green,
    linewidth=3,
    marker="s",
    markersize=9,
    markerfacecolor=yellow,
    markeredgecolor="white"
)

ax[2, 1].fill_between(
    list(x6),
    monthly_orders["total_orders"].tolist(),
    color=green,
    alpha=0.15
)

ax[2, 1].set_xticks(list(x6))
ax[2, 1].set_xticklabels(
    monthly_orders["month"],
    rotation=25
)

ax[2, 1].set_title(
    "Monthly Orders Trend",
    color=green,
    fontsize=14,
    fontweight="bold"
)

ax[2, 1].set_ylabel("Total Orders")
ax[2, 1].grid(alpha=0.15)

# FINAL CHART STYLING
for row in ax:
    for chart in row:
        chart.spines["top"].set_visible(False)
        chart.spines["right"].set_visible(False)
        chart.spines["left"].set_color("#DDD6FE")
        chart.spines["bottom"].set_color("#DDD6FE")
        chart.tick_params(colors=dark)

# LAYOUT
plt.tight_layout(rect=[0, 0, 1, 0.97])

# SAVE DASHBOARD
plt.savefig(
    "KPI_Dashboard.png",
    dpi=300,
    bbox_inches="tight",
    facecolor=fig.get_facecolor()
)

print("6-Chart KPI Dashboard Created Successfully!")
print("Customer Churn:", churn_value, "%")
print("On-Time Delivery:", delivery_value, "%")
print("Monthly Sales Chart Added!")
print("Monthly Orders Chart Added!")

plt.show()