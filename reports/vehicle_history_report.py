from pathlib import Path
import webbrowser
import pandas as pd
import json

def generate_vehicle_history_report(
    plate,
    csv_path="data/detections.csv"
):

    if not Path(csv_path).exists():

        print("detections.csv not found")
        return

    try:

        df = pd.read_csv(csv_path)

    except Exception as e:

        print(f"Error reading CSV: {e}")

        return

    matches = df[

        df["plate"]
        .str.upper()
        ==
        plate.upper()

    ]

    if len(matches) == 0:

        print("Vehicle not found")
        return

    latest = matches.iloc[-1]

    watchlist_value = str(

        latest.get(
            "watchlist",
            "False"
        )

    ).lower() == "true"

    html_rows = ""

    for _, row in matches.iterrows():

        html_rows += f"""
        <tr>
            <td>{row['timestamp']}</td>
            <td>{row['confidence']:.2f}%</td>
            <td>
                {'🚨' if str(row.get('watchlist', False)).lower() == 'true' else '-'}
            </td>
        </tr>
        """

    output_path = (
        f"reports/history_{plate}.html"
    )

    evidence_html = ""

    evidence_dir = Path(
        "evidence"
    ) / plate

    if evidence_dir.exists():

        images = sorted(

            evidence_dir.glob("*.jpg"),

            reverse=True

        )

        for img in images:

            relative_path = (
                "../"
                + str(img).replace(
                    "\\",
                    "/"
                )
            )

            badge = ""

            if "WATCHLIST" in img.name:

                badge = """
                <div class="watchlist-badge">
                    🚨 WATCHLIST
                </div>
                """

            evidence_html += f"""
            <div class="evidence-card">

                {badge}

                <img src="{relative_path}">

                <p>{img.stem}</p>

            </div>
            """

    if not evidence_html:

        evidence_html = """
        <p
        style="
        text-align:center;
        color:#9ca3af;
        ">
        No evidence images available
        </p>
        """

    lat = None
    lon = None

    metadata_file = (
        Path("evidence")
        /
        plate
        /
        "metadata.json"
    )

    if metadata_file.exists():

        try:

            metadata = json.loads(

                metadata_file.read_text(
                    encoding="utf-8"
                )

            )

            lat = metadata.get("lat")

            lon = metadata.get("lon")

        except Exception:

            lat = None
            lon = None

    map_html = ""

    if lat and lon:

        map_html = f"""
        <iframe
            width="100%"
            height="450"
            frameborder="0"
            scrolling="no"
            src="https://www.openstreetmap.org/export/embed.html?bbox={float(lon)-0.05}%2C{float(lat)-0.05}%2C{float(lon)+0.05}%2C{float(lat)+0.05}&layer=mapnik&marker={lat}%2C{lon}">
        </iframe>
        """

    map_section = ""

    if map_html:

        map_section = f"""
        <div class="card">

        <h2>
        🗺️ Vehicle Location
        </h2>

        {map_html}

        </div>
        """

    html = f"""
<!DOCTYPE html>
<html>

<head>

<title>
Vehicle History Report
</title>

<style>

body {{
    background:#111827;
    color:white;
    font-family:Arial;
    padding:30px;
}}

.container {{
    max-width:1200px;
    margin:auto;
}}

.card {{
    background:#1f2937;
    padding:20px;
    border-radius:12px;
    margin-bottom:20px;
}}

h1 {{
    color:#22d3ee;
}}

table {{
    width:100%;
    border-collapse:collapse;
}}

th, td {{
    border:1px solid #374151;
    padding:10px;
}}

th {{
    background:#111827;
}}

.value {{
    color:#22d3ee;
}}

.gallery {{

    display:flex;

    flex-wrap:wrap;

    gap:20px;

}}

.evidence-card {{

    background:#111827;

    padding:10px;

    border-radius:10px;

    width:280px;

}}

.evidence-card img {{

    width:100%;

    border-radius:8px;

    border:2px solid #374151;

}}

.evidence-card p {{

    text-align:center;

    color:#9ca3af;

    margin-top:10px;

}}

.watchlist-badge {{

    background:#dc2626;

    color:white;

    padding:8px;

    border-radius:8px;

    text-align:center;

    font-weight:bold;

    margin-bottom:10px;

}}

</style>

</head>

<body>

<div class="container">

<div class="card">

<h1>
🚗 Vehicle History Report
</h1>

<table>

<tr>
<td>Plate Number</td>
<td class="value">{plate}</td>
</tr>

<tr>
<td>State</td>
<td>{latest['state']}</td>
</tr>

<tr>
<td>District</td>
<td>{latest['district']}</td>
</tr>

<tr>
<td>RTO Office</td>
<td>{latest['rto']}</td>
</tr>

<tr>
<td>Total Detections</td>
<td>{len(matches)}</td>
</tr>

<tr>
<td>First Seen</td>
<td>{matches.iloc[0]['timestamp']}</td>
</tr>

<tr>
<td>Last Seen</td>
<td>{matches.iloc[-1]['timestamp']}</td>
</tr>

<tr>
<td>Highest Confidence</td>
<td>{matches['confidence'].max():.2f}%</td>
</tr>

<tr>
<td>Watchlist</td>
<td
style="
color:{'#ef4444' if watchlist_value else '#22c55e'};
font-weight:bold;
">
{'YES' if watchlist_value else 'NO'}
</td>
</tr>

</table>

</div>

{map_section}

<div class="card">

<h2>
📜 Detection Timeline
</h2>

<table>

<tr>
<th>Timestamp</th>
<th>Confidence</th>
<th>Watchlist</th>
</tr>

{html_rows}

</table>

</div>

<div class="card">

<h2>
📷 Evidence Gallery
</h2>

<div class="gallery">

{evidence_html}

</div>

</div>

</body>

</html>
"""

    Path(output_path).write_text(
        html,
        encoding="utf-8"
    )

    webbrowser.open(
        Path(output_path)
        .resolve()
        .as_uri()
    )

    print(
        "History Report Generated:",
        output_path
    )