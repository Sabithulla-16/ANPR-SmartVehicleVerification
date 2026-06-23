import pandas as pd
from pathlib import Path
import webbrowser
import plotly.express as px


def generate_dashboard():

    csv_path = "data/detections.csv"

    if not Path(csv_path).exists():

        print("detections.csv not found")
        return

    try:

        df = pd.read_csv(csv_path)

    except Exception as e:

        print(f"Error reading CSV: {e}")
        return

    if len(df) == 0:

        print("No detections found")
        return

    # =========================
    # Summary Stats
    # =========================

    total_detections = len(df)

    unique_vehicles = df["plate"].nunique()

    avg_confidence = round(
        df["confidence"].mean(),
        2
    )

    top_vehicle = "N/A"

    if not df["plate"].empty:

        top_vehicle = (
            df["plate"]
            .value_counts()
            .idxmax()
        )

    watchlist_count = 0

    if "watchlist" in df.columns:

        watchlist_count = (

            df["watchlist"]

            .astype(str)

            .str.lower()

            .eq("true")

            .sum()

        )

    # =========================
    # Vehicle Frequency
    # =========================

    top_vehicles = (
        df["plate"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    top_vehicles.columns = [
        "Plate",
        "Count"
    ]

    vehicle_chart = px.bar(

        top_vehicles,

        x="Plate",

        y="Count",

        text="Count",

        title="Vehicle Frequency"

    )

    vehicle_chart.update_layout(

        template="plotly_dark",

        height=500,

        title_x=0.5

    )

    vehicle_chart_html = vehicle_chart.to_html(
        full_html=False
    )

    # =========================
    # State Distribution
    # =========================

    state_data = (

        df["state"]

        .value_counts()

        .reset_index()

    )

    state_data.columns = [

        "State",

        "Count"

    ]

    state_chart = px.pie(

        state_data,

        names="State",

        values="Count",

        hole=0.45,

        title="State Distribution"

    )

    state_chart.update_layout(

        template="plotly_dark",

        height=500,

        title_x=0.5

    )

    state_chart_html = state_chart.to_html(
        full_html=False
    )

    # =========================
    # Confidence Trend
    # =========================

    df["timestamp"] = pd.to_datetime(
        df["timestamp"]
    )

    confidence_chart = px.line(

        df,

        x="timestamp",

        y="confidence",

        markers=True,

        title="Confidence Trend"

    )

    confidence_chart.update_layout(

        template="plotly_dark",

        height=500,

        title_x=0.5

    )

    confidence_chart_html = confidence_chart.to_html(
        full_html=False
    )

    # =========================
    # Detection Timeline
    # =========================

    timeline = (

        df.groupby(

            df["timestamp"].dt.hour

        )

        .size()

        .reset_index(name="count")

    )

    timeline.columns = [

        "Hour",

        "Count"

    ]

    timeline = timeline.sort_values(
        "Hour"
    )

    timeline_chart = px.bar(

        timeline,

        x="Hour",

        y="Count",

        text="Count",

        title="Detection Timeline"

    )

    timeline_chart.update_layout(

        template="plotly_dark",

        height=500,

        title_x=0.5

    )

    timeline_chart_html = timeline_chart.to_html(
        full_html=False
    )

    # =========================
    # Tables
    # =========================

    top_states = (
        df["state"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    top_states.columns = [
        "State",
        "Count"
    ]

    top_rtos = (
        df["rto"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    top_rtos.columns = [
        "RTO",
        "Count"
    ]

    recent_detections = (

        df.sort_values(
            "timestamp",
            ascending=False
        )

        .head(20)

    )

    # =========================
    # HTML
    # =========================

    html = f"""
<!DOCTYPE html>
<html>

<head>

<title>
Smart Vehicle Analytics Dashboard
</title>

<style>

body {{
    background:#111827;
    color:white;
    font-family:Arial;
    padding:30px;
}}

h1 {{
    color:#22d3ee;
}}

.cards {{
    display:flex;
    gap:20px;
    flex-wrap:wrap;
    margin-bottom:40px;
}}

.card {{
    background:#1f2937;
    padding:20px;
    border-radius:12px;
    min-width:220px;
}}

.card h2 {{
    margin:0;
    color:#9ca3af;
}}

.card p {{
    font-size:28px;
    margin-top:10px;
    color:#22d3ee;
}}

.section {{
    margin-top:50px;
}}

table {{
    width:100%;
    border-collapse:collapse;
    margin-top:20px;
}}

th, td {{
    border:1px solid #374151;
    padding:12px;
}}

th {{
    background:#1f2937;
}}

</style>

</head>

<body>

<h1>
📊 Smart Vehicle Analytics Dashboard
</h1>

<div class="cards">

<div class="card">
<h2>Total Detections</h2>
<p>{total_detections}</p>
</div>

<div class="card">
<h2>Unique Vehicles</h2>
<p>{unique_vehicles}</p>
</div>

<div class="card">
<h2>Avg Confidence</h2>
<p>{avg_confidence}%</p>
</div>

<div class="card">
<h2>Top Vehicle</h2>
<p>{top_vehicle}</p>
</div>

<div class="card">
<h2>Watchlist Alerts</h2>
<p>{watchlist_count}</p>
</div>

</div>

<div class="section">

<h2>
📈 Detection Timeline
</h2>

{timeline_chart_html}

</div>

<div class="section">

<h2>
🚗 Vehicle Frequency
</h2>

{vehicle_chart_html}

</div>

<div class="section">

<h2>
🌎 State Distribution
</h2>

{state_chart_html}

</div>

<div class="section">

<h2>
📉 Confidence Trend
</h2>

{confidence_chart_html}

</div>

<div class="section">

<h2>
🚘 Top Vehicles
</h2>

{top_vehicles.to_html(index=False)}

</div>

<div class="section">

<h2>
🗺️ Top States
</h2>

{top_states.to_html(index=False)}

</div>

<div class="section">

<h2>
🏢 Top RTO Offices
</h2>

{top_rtos.to_html(index=False)}

</div>

<div class="section">

<h2>
🕒 Recent Detections
</h2>

{recent_detections.to_html(index=False)}

</div>

</body>

</html>
"""

    output = "dashboard/dashboard.html"

    Path("dashboard").mkdir(
        exist_ok=True
    )

    Path(output).write_text(

        html,

        encoding="utf-8"

    )

    webbrowser.open(

        Path(output)

        .resolve()

        .as_uri()

    )

    print(
        "Dashboard Generated:",
        output
    )


if __name__ == "__main__":

    generate_dashboard()