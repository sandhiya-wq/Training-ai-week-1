import pandas as pd 
from pathlib import Path 
import pandas as pd 
base_dir = Path(__file__).resolve().parent


# Read CSV files


customers = pd.read_csv(base_dir / "customers.csv") 
orders = pd.read_csv(base_dir / "orders.csv") 
customers.columns = customers.columns.str.strip() 
orders.columns = orders.columns.str.strip()
print("CUSTOMERS COLS:", customers.columns.tolist()) 
print("ORDERS COLS:", orders.columns.tolist())

# 1. INNER JOIN 
inner_join = pd.merge( 
customers, 
orders, 
on="customer_id", 
how="inner" ) 
print(inner_join) 
print("Inner join rows:", len(inner_join))


# 2. LEFT JOIN
left_join = pd.merge(
    customers,
    orders,
    on="customer_id",
    how="left"
)

no_orders = left_join[left_join["order_id"].isna()]

print("\nCUSTOMERS WITH NO ORDERS:")
print(no_orders[["customer_id", "name"]])


# 3. OUTER JOIN
outer_join = pd.merge(
    customers,
    orders,
    on="customer_id",
    how="outer",
    indicator=True
)

unmatched_orders = outer_join[
    outer_join["_merge"] == "right_only"
]

print("\nORDER WITHOUT CUSTOMER:")
print(unmatched_orders[["customer_id"]])


# 4. EXPLANATION
print("\nJOIN EXPLANATION:")
print("Inner Join: Returns only matching records.")
print("Left Join: Returns all customers and matching orders.")
print("Outer Join: Returns all matching and unmatched records.")

