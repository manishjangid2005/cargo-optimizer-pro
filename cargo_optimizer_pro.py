
import pandas as pd
import streamlit as st
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Cargo Optimizer Pro", page_icon="🚚", layout="wide")
st.title("🚚 Cargo Optimizer Pro – Smart Logistics Loading System")
st.write("Upload a cargo CSV or use provided sample dataset. Optimizes loading for maximum profit (fractional allowed).")

st.sidebar.header("Options")
use_sample = st.sidebar.checkbox("Use sample dataset (provided)", value=True)
uploaded_file = None if use_sample else st.sidebar.file_uploader("Upload Cargo CSV", type=["csv"])
capacity = st.sidebar.number_input("Truck Capacity (kg)", min_value=10, max_value=2000, value=800, step=10)
show_fraction_only = st.sidebar.checkbox("Show only items with fraction < 1", value=False)

# determine sample csv path relative to this script
script_dir = Path(__file__).resolve().parent
sample_path = script_dir / "cargo_items.csv"

if use_sample:
    if sample_path.exists():
        data = pd.read_csv(sample_path)
    else:
        st.error(f"Sample dataset not found at {sample_path}. Upload a CSV or place cargo_items.csv next to the script.")
        st.stop()
else:
    try:
        data = pd.read_csv(uploaded_file)
    except Exception as e:
        st.error(f"Failed to read uploaded CSV: {e}")
        st.stop()


# basic validation
required_cols = {'Item','Weight','Profit'}
if not required_cols.issubset(set(data.columns)):
    st.error(f"CSV must contain columns: {required_cols}")
    st.stop()

# ---------- CSV validation ----------
# ensure Weight and Profit are numeric; drop invalid rows and warn the user
data_orig_count = len(data)
data['Weight'] = pd.to_numeric(data['Weight'], errors='coerce')
data['Profit'] = pd.to_numeric(data['Profit'], errors='coerce')

invalid_mask = data['Weight'].isna() | data['Profit'].isna()
if invalid_mask.any():
    bad_rows = data[invalid_mask]
    st.warning(f"{len(bad_rows)} row(s) removed because Weight/Profit were not numeric. See sample of removed rows below.")
    st.dataframe(bad_rows.head(10))
    data = data[~invalid_mask].copy()

# remove non-positive or zero weights (can't take fraction of zero-weight item)
zero_weight_mask = data['Weight'] <= 0
if zero_weight_mask.any():
    bad = data[zero_weight_mask]
    st.warning(f"{len(bad)} row(s) removed because Weight <= 0 (invalid for knapsack).")
    st.dataframe(bad.head(10))
    data = data[~zero_weight_mask].copy()

if data.empty:
    st.error("No valid rows left after validation. Upload a valid CSV with numeric, positive Weight and Profit columns.")
    st.stop()

# populate category filter options from loaded data (optional)
categories = []
if 'Category' in data.columns:
    categories = sorted([c for c in data['Category'].dropna().unique()])
category_filter = st.sidebar.multiselect("Filter by Category (optional)", options=categories)

data['Ratio'] = data['Profit'] / data['Weight']
data = data.sort_values(by='Ratio', ascending=False).reset_index(drop=True)

# apply category filter if selected
if category_filter:
    data = data[data['Category'].isin(category_filter)]

remaining_capacity = capacity
total_profit = 0.0
loaded = []

for _, row in data.iterrows():
    if remaining_capacity <= 0:
        break
    wt = float(row['Weight'])
    pr = float(row['Profit'])
    if wt <= remaining_capacity:
        loaded.append({'Item': row['Item'], 'Weight': wt, 'Profit': pr, 'Fraction': 1.0, 'Category': row.get('Category','')})
        remaining_capacity -= wt
        total_profit += pr
    else:
        frac = remaining_capacity / wt
        loaded.append({'Item': row['Item'], 'Weight': remaining_capacity, 'Profit': round(pr * frac,2), 'Fraction': round(frac,3), 'Category': row.get('Category','')})
        total_profit += pr * frac
        remaining_capacity = 0

loaded_df = pd.DataFrame(loaded)
if show_fraction_only:
    loaded_df = loaded_df[loaded_df['Fraction'] < 1]

col1, col2 = st.columns([2,1])
with col1:
    st.subheader("Selected Items for Loading")
    st.dataframe(loaded_df)

    # allow user to download the loaded items as CSV
    if not loaded_df.empty:
        csv = loaded_df.to_csv(index=False)
        st.download_button("Download loaded items as CSV", data=csv, file_name="loaded_items.csv", mime="text/csv")

    # Bar: Profit contribution
    if not loaded_df.empty:
        fig_bar = px.bar(loaded_df, x='Item', y='Profit', color='Fraction', title="Profit Contribution of Loaded Items", text='Fraction')
        st.plotly_chart(fig_bar, use_container_width=True)

with col2:
    st.subheader("Summary")
    st.metric("Total Profit (approx.)", f"₹ {round(total_profit,2)}")
    used = capacity - remaining_capacity
    st.metric("Used Capacity", f"{round(used,2)} kg")
    st.metric("Remaining Capacity", f"{round(remaining_capacity,2)} kg")
    st.subheader("Profit by Category")
    if not loaded_df.empty:
        cat = loaded_df.groupby('Category', dropna=False)['Profit'].sum().reset_index()
        fig_pie = px.pie(cat, values='Profit', names='Category', title="Profit Distribution by Category")
        st.plotly_chart(fig_pie, use_container_width=True)
    else:
        st.write("No items loaded.")

st.markdown("---")
st.markdown("**Developed by [Manish Jangid](https://github.com/manishjangid2005)** | Data-driven Logistics Dashboard using Fractional Knapsack (Greedy Algorithm)")

