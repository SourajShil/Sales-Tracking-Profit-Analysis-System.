import streamlit as st
import pandas as pd
import os

FILE = "sales.csv"

# Create file if not exists
if not os.path.exists(FILE):
    df = pd.DataFrame(columns=["Product", "Cost", "Selling", "Quantity"])
    df.to_csv(FILE, index=False)

# Load data
df = pd.read_csv(FILE)

# Clean data
df = df.dropna()
df = df[df["Product"] != ""]

st.title("📊 Sales Tracking & Profit Analysis System")

# -------- ADD RECORD -------- #
st.subheader("Add Product")

product = st.text_input("Product Name")
cost = st.number_input("Cost Price", min_value=0.0)
selling = st.number_input("Selling Price", min_value=0.0)
qty = st.number_input("Quantity", min_value=1)

if st.button("Add"):
    if product.strip() == "":
        st.error("Product name required")
    else:
        new_data = pd.DataFrame([[product, cost, selling, qty]],
                                columns=df.columns)
        df = pd.concat([df, new_data], ignore_index=True)
        df.to_csv(FILE, index=False)
        st.success("Added successfully!")

# -------- VIEW RECORDS -------- #
st.subheader("All Records")
st.dataframe(df)

# -------- UPDATE RECORD -------- #
st.subheader("Update Record")

if not df.empty:
    selected = st.selectbox("Select product to update", df["Product"])

    record = df[df["Product"] == selected].iloc[0]

    new_cost = st.number_input("New Cost", value=float(record["Cost"]))
    new_selling = st.number_input("New Selling", value=float(record["Selling"]))
    new_qty = st.number_input("New Quantity", value=int(record["Quantity"]))

    if st.button("Update"):
        df.loc[df["Product"] == selected, ["Cost", "Selling", "Quantity"]] = [
            new_cost, new_selling, new_qty
        ]
        df.to_csv(FILE, index=False)
        st.success("Updated successfully!")

# -------- DELETE RECORD -------- #
st.subheader("Delete Record")

if not df.empty:
    delete_item = st.selectbox("Select product to delete", df["Product"], key="delete")

    if st.button("Delete"):
        df = df[df["Product"] != delete_item]
        df.to_csv(FILE, index=False)
        st.warning("Deleted successfully!")

# -------- ANALYSIS -------- #
st.subheader("Analysis")

if not df.empty:
    df["Sales"] = df["Selling"] * df["Quantity"]
    df["Profit"] = (df["Selling"] - df["Cost"]) * df["Quantity"]

    st.write("Total Sales:", df["Sales"].sum())
    st.write("Total Profit:", df["Profit"].sum())

    # Most sold product
    most_sold = df.loc[df["Quantity"].idxmax()]
    st.write("Most Sold Product:", most_sold["Product"])

    # Profit/Loss per product
    st.subheader("Profit / Loss per Product")
    st.dataframe(df[["Product", "Profit"]])

# -------- CHART -------- #
st.subheader("Sales Chart")

if not df.empty:
    st.bar_chart(df.set_index("Product")["Quantity"])

# -------- EXPORT REPORT -------- #
st.subheader("Export Report")

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Report",
    data=csv,
    file_name="sales_report.csv",
    mime="text/csv"
)