from pathlib import Path
from datetime import datetime


def generate_report(
    details,
    confidence,
    image_path,
    watchlist=False,
    output_path="reports/vehicle_report.html"
):

    Path(
        output_path
    ).parent.mkdir(
        parents=True,
        exist_ok=True
    )

    status = (
        "VALID"
        if details.get("valid")
        else "INVALID"
    )

    status_color = (
        "#22c55e"
        if details.get("valid")
        else "#ef4444"
    )

    image_exists = Path(
        image_path
    ).exists()

    image_html = ""

    if image_exists:

        image_html = f"""
        <img src="../{image_path}">
        """

    else:

        image_html = """
        <p
        style="
        color:#9ca3af;
        text-align:center;
        ">
        Image Not Available
        </p>
        """

    lat = details.get("lat")
    lon = details.get("lon")

    generated_time = datetime.now().strftime(
        "%d-%m-%Y %H:%M:%S"
    )

    watchlist_status = (
        "YES"
        if watchlist
        else "NO"
    )

    watchlist_color = (
        "#ef4444"
        if watchlist
        else "#22c55e"
    )

    watchlist_text = (
        "WATCHLIST VEHICLE DETECTED"
        if watchlist
        else "NORMAL VEHICLE"
    )

    watchlist_reason = details.get(
        "watchlist_reason",
        "N/A"
    )

    osm_embed = ""

    if lat and lon:

        lat = float(lat)
        lon = float(lon)

        osm_embed = f"""
        <iframe
            width="100%"
            height="450"
            frameborder="0"
            scrolling="no"
            src="https://www.openstreetmap.org/export/embed.html?bbox={lon-0.05}%2C{lat-0.05}%2C{lon+0.05}%2C{lat+0.05}&layer=mapnik&marker={lat}%2C{lon}">
        </iframe>
        """

    map_section = ""

    if osm_embed:

        map_section = f"""
        <div class="card">

        <h2>
        🗺️ RTO Location
        </h2>

        {osm_embed}

        </div>
        """

    html = f"""
<!DOCTYPE html>
<html>

<head>

<meta charset="utf-8">

<title>
Smart Vehicle Verification Report
</title>

<style>

body {{
    font-family: Arial, sans-serif;
    background: #111827;
    color: white;
    padding: 30px;
    margin: 0;
}}

.container {{
    max-width: 1200px;
    margin: auto;
}}

.card {{
    background: #1f2937;
    padding: 20px;
    border-radius: 12px;
    margin-bottom: 20px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.4);
}}

h1 {{
    color: #22d3ee;
    margin-bottom: 5px;
}}

.subtitle {{
    color: #9ca3af;
    margin-bottom: 25px;
}}

h2 {{
    color: #22d3ee;
}}

table {{
    width: 100%;
    border-collapse: collapse;
}}

td {{
    padding: 12px;
    border-bottom: 1px solid #374151;
}}

td:first-child {{
    width: 220px;
    color: #9ca3af;
}}

.valid {{
    color: #22c55e;
    font-weight: bold;
}}

.watchlist {{
    font-weight: bold;
}}

img {{
    width: 100%;
    border-radius: 10px;
    border: 2px solid #374151;
}}

.footer {{
    text-align: center;
    color: #6b7280;
    margin-top: 30px;
}}

</style>

</head>

<body>

<div class="container">

<div class="card">

{
f'''
<div
style="
background:#7f1d1d;
color:white;
padding:15px;
border-radius:10px;
margin-bottom:20px;
font-size:20px;
font-weight:bold;
text-align:center;
">
🚨 WATCHLIST VEHICLE DETECTED
</div>
'''
if watchlist else ''
}

<h1>
🚗 Smart Vehicle Verification Report
</h1>

<p class="subtitle">
AI-Based Vehicle Identification & RTO Verification System
</p>

<table>

<tr>
<td>Plate Number</td>
<td>{details.get("plate","-")}</td>
</tr>

<tr>
<td>State</td>
<td>{details.get("state_name","-")}</td>
</tr>

<tr>
<td>District</td>
<td>{details.get("district","-")}</td>
</tr>

<tr>
<td>RTO Office</td>
<td>{details.get("office","-")}</td>
</tr>

<tr>
<td>Series</td>
<td>{details.get("series","-")}</td>
</tr>

<tr>
<td>Registration Number</td>
<td>{details.get("number","-")}</td>
</tr>

<tr>
<td>Confidence Score</td>
<td>{confidence:.2f}%</td>
</tr>

<tr>
<td>Status</td>
<td style="color: {status_color}; font-weight: bold;">
{status}
</td>
</tr>

<tr>
<td>Watchlist</td>
<td
style="
color:{watchlist_color};
font-weight:bold;
">
{watchlist_status}
</td>
</tr>

<tr>
<td>Watchlist Reason</td>
<td
style="
color:#ef4444;
font-weight:bold;
">
{watchlist_reason}
</td>
</tr>

<tr>
<td>Alert</td>
<td
style="
color:{watchlist_color};
font-weight:bold;
">
{watchlist_text}
</td>
</tr>

<tr>
<td>Latitude</td>
<td>{details.get("lat","N/A")}</td>
</tr>

<tr>
<td>Longitude</td>
<td>{details.get("lon","N/A")}</td>
</tr>

<tr>
<td>Generated On</td>
<td>{generated_time}</td>
</tr>

</table>

</div>

<div class="card">

<h2>
📷 Detection Image
</h2>

{image_html}

{map_section}

<div class="footer">

Smart Vehicle Verification System

</div>

</div>

</body>

</html>
"""

    Path(output_path).write_text(
        html,
        encoding="utf-8"
    )

    return output_path