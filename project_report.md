
# Cargo Optimizer Pro — Project Report

## 1. Project Title
**Cargo Optimizer Pro: Fractional Knapsack for Smart Truck Loading**

## 2. Objective
Optimize cargo loading to maximize profit for a truck with limited capacity. Items may be loaded fractionally (e.g., partial crates).

## 3. Dataset
A realistic sample dataset `cargo_items.csv` is provided (15 items). Columns: `Item`, `Weight` (kg), `Profit` (₹), `Category`, `Volume`, `Destination`.

## 4. Algorithm
We use the **Fractional Knapsack (Greedy)** algorithm:
1. Compute profit-to-weight ratio for each item.
2. Sort items by this ratio in descending order.
3. Load full items while capacity allows; load fractional part of next item if necessary.

**Time Complexity:** O(n log n) due to sorting.
**Space Complexity:** O(n).

## 5. Implementation
Language: Python. Libraries: pandas, streamlit, plotly.

Run the dashboard with:
```
pip install streamlit plotly pandas
streamlit run cargo_optimizer_pro.py
```

## 6. UI & Visualizations
- Interactive dashboard (Streamlit) to upload dataset and set capacity.
- Bar chart: Profit contribution per loaded item.
- Pie chart: Profit distribution by category.
- Summary metrics: Total profit, used capacity, remaining capacity.

## 7. Real-World Use Case
Logistics companies can use this to choose which consignments to prioritize when truck space is limited, maximizing revenue from constrained trips.

## 8. Enhancements (Optional / Future Work)
- Map integration for destinations (Plotly mapbox).
- Volume-based constraint in addition to weight.
- Multi-truck allocation (bin-packing extension).
- ML-based forecasting of profit per route/destination.

## 9. Screenshots / Outputs
Include screenshots of the dashboard when submitting. For demo, run the streamlit app and capture images.

## 10. Conclusion
The greedy fractional knapsack provides optimal allocation when fractional loading allowed. The presented dashboard makes the solution accessible, interactive, and visually appealing for evaluation.
