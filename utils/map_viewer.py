import webbrowser

def open_osm(lat, lon):

    if lat is None or lon is None:

        print(
            "Location not available"
        )

        return

    url = (
        f"https://www.openstreetmap.org/"
        f"?mlat={lat}"
        f"&mlon={lon}"
        f"#map=15/{lat}/{lon}"
    )

    webbrowser.open(url)