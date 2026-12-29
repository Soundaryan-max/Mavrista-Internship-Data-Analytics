import sqlite3
import pandas as pd

conn = sqlite3.connect("sales.db")

# 1. Daily Active Users
dau = pd.read_sql_query("""
SELECT activity_date,
COUNT(DISTINCT customer_id) AS DAU
FROM activity
GROUP BY activity_date
ORDER BY activity_date
""", conn)

# 2. Average Order Value
aov = pd.read_sql_query("""
SELECT ROUND(AVG(order_value), 2) AS Average_Order_Value
FROM orders
""", conn)

# 3. Customer Churn Rate
churn = pd.read_sql_query("""
SELECT ROUND(
100.0 * SUM(CASE WHEN status = 'Inactive' THEN 1 ELSE 0 END)
/ COUNT(*), 2) AS Churn_Rate
FROM customers
""", conn)

# 4. On-Time Delivery Rate
delivery = pd.read_sql_query("""
SELECT ROUND(
100.0 * SUM(
CASE WHEN delivered_date <= promised_date THEN 1 ELSE 0 END
) / COUNT(*), 2) AS On_Time_Rate
FROM deliveries
""", conn)

print("\nDAILY ACTIVE USERS")
print(dau)

print("\nAVERAGE ORDER VALUE")
print(aov)

print("\nCUSTOMER CHURN RATE")
print(churn)

print("\nON-TIME DELIVERY RATE")
print(delivery)

conn.close()