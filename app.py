import pandas as pd
import streamlit as st

sales = pd.read_csv("sales.csv")
sales["units"] = pd.to_numeric(sales["units"], errors="coerce").fillna(0)
sales["revenue"] = pd.to_numeric(sales["revenue"], errors="coerce").fillna(0)

regions = ["All"] + sorted(sales["region"].dropna().unique().tolist())
selected_region = st.sidebar.selectbox("Region", regions)

filtered_sales = sales if selected_region == "All" else sales[sales["region"] == selected_region]
st.dataframe(filtered_sales)

if filtered_sales.empty:
    st.warning("No sales rows match the selected region.")
else:
    st.download_button(
        "Download filtered rows",
        data=filtered_sales.to_csv(index=False),
        file_name=f"sales_{selected_region.lower()}.csv",
        mime="text/csv",
    )

revenue_by_region = filtered_sales.groupby("region")["revenue"].sum()
st.bar_chart(revenue_by_region)

units_per_date = filtered_sales.groupby("date")["units"].sum()
st.line_chart(units_per_date)
