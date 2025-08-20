import marimo

__generated_with = "0.8.0"
app = marimo.App(width="medium")


@app.cell
def __():
    # Author: 23f2005481@ds.study.iitm.ac.in
    # This notebook demonstrates interactive data analysis in Marimo.
    import marimo as mo
    import numpy as np
    import pandas as pd
    import plotly.express as px

    mo.md(
        """
        # 📈 Interactive Sales Analysis
        **Author:** 23f2005481@ds.study.iitm.ac.in
        
        This notebook uses Marimo's reactive features to analyze synthetic sales data.
        Use the widgets below to control the analysis in real-time.
        """
    )
    return mo, np, pd, px


@app.cell
def __(mo):
    # CELL 1: Interactive Controls
    # These widgets drive the entire analysis. Other cells react to their values.
    sample_size = mo.ui.slider(
        start=30, stop=365, step=5, value=180, label="Sample Size (days)"
    )

    sales_threshold = mo.ui.slider(
        start=500, stop=2000, step=50, value=1200, label="Highlight Sales Above ($)"
    )
    return sample_size, sales_threshold


@app.cell
def __(mo):
    mo.md(f"""
    ## ⚙️ Analysis Controls
    Adjust the sliders to see the notebook react and update instantly.
    
    {mo.vstack([sample_size, sales_threshold])}
    """)
    return


@app.cell
def __(np, pd, sample_size):
    # CELL 2: Data Generation and Filtering
    # This cell creates a raw dataset and then filters it based on the 
    # `sample_size` slider from Cell 1.
    
    # Data Flow: sample_size (widget) -> filtered_data (output)
    
    np.random.seed(42)
    dates = pd.date_range(start="2024-01-01", periods=365, freq="D")
    base_sales = np.random.normal(1000, 200, len(dates))
    seasonal_factor = 1 + 0.3 * np.sin(2 * np.pi * np.arange(len(dates)) / 365)
    trend = np.linspace(0, 500, len(dates))
    daily_sales = np.maximum(0, base_sales * seasonal_factor + trend)
    
    raw_data = pd.DataFrame({
        "date": dates,
        "daily_sales": daily_sales,
        "month": dates.month_name(),
        "day_of_week": dates.day_name(),
    })
    
    # Reactive filtering based on the slider value
    filtered_data = raw_data.head(sample_size.value).copy()
    return base_sales, daily_sales, dates, filtered_data, raw_data, seasonal_factor, trend


@app.cell
def __(filtered_data, mo, px, sales_threshold):
    # CELL 3: Dynamic Visualization and Output
    # This cell depends on the `filtered_data` from Cell 2 and the
    # `sales_threshold` widget from Cell 1 to generate dynamic text and a chart.

    # Data Flow: filtered_data + sales_threshold -> Markdown Output & Plotly Chart
    
    avg_sales = filtered_data["daily_sales"].mean()
    peak_sales_day = filtered_data.loc[filtered_data["daily_sales"].idxmax()]
    days_above_threshold = (filtered_data["daily_sales"] > sales_threshold.value).sum()

    # Dynamic Markdown reporting the key findings
    summary_md = mo.md(f"""
    ## 📊 Analysis Results
    - **Average Daily Sales:** `${avg_sales:,.2f}`
    - **Peak Sales Day:** `${peak_sales_day['daily_sales']:,.2f}` on `{peak_sales_day['date'].strftime('%Y-%m-%d')}`
    - **Days Above Threshold of `${sales_threshold.value}`:** `{days_above_threshold}` days
    """)

    # Interactive Plotly chart that reacts to the controls
    fig = px.line(
        filtered_data,
        x="date",
        y="daily_sales",
        title=f"Daily Sales for First {len(filtered_data)} Days",
        template="plotly_white",
        labels={"daily_sales": "Daily Sales ($)", "date": "Date"}
    )
    fig.add_hline(
        y=sales_threshold.value,
        line_dash="dash",
        line_color="#e74c3c",
        annotation_text=f"Threshold: ${sales_threshold.value}"
    )
    fig.update_layout(height=450, hovermode="x unified")
    
    chart = mo.ui.plotly(fig)

    mo.vstack([summary_md, chart])
    return avg_sales, chart, days_above_threshold, fig, peak_sales_day, summary_md


@app.cell
def __():
    # This cell is intentionally left empty.
    # In Marimo, you can have empty cells to help structure your notebook.
    return


if __name__ == "__main__":
    app.run()
