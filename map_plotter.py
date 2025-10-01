import folium
from folium import plugins

def plot_route(hops, host, marker_every=2):
    """
    hops: list of dicts [{'ip':..., 'rtt':..., 'lat':..., 'lon':..., 'city':..., 'country':...}]
    marker_every: place marker on every Nth hop for clarity
    """
    # Filter hops with valid lat/lon
    valid_hops = [h for h in hops if 'lat' in h and h['lat'] is not None]
    if not valid_hops:
        print("❌ No locations to plot")
        return

    start_coords = (valid_hops[0]['lat'], valid_hops[0]['lon'])
    m = folium.Map(location=start_coords, zoom_start=2)

    prev = None
    for i, hop in enumerate(valid_hops):
        lat, lon = hop['lat'], hop['lon']
        city, country = hop.get('city','Unknown'), hop.get('country','Unknown')
        ip, rtt = hop['ip'], hop['rtt']

        # Reduce marker density
        if i % marker_every == 0 or i == len(valid_hops)-1:
            color = "blue" if rtt and rtt < 100 else "orange"
            folium.CircleMarker(
                [lat, lon],
                radius=6,
                color=color,
                fill=True,
                fill_color=color,
                popup=f"{ip}\n{city}, {country}\nRTT: {rtt if rtt else '?'} ms"
            ).add_to(m)

        # Draw line with arrows
        if prev:
            line = folium.PolyLine([prev, (lat, lon)], color="gray", weight=2.5)
            m.add_child(line)
            plugins.PolyLineTextPath(
                line,
                '➤',
                repeat=True,
                offset=7,
                attributes={'fill': 'black', 'font-weight':'bold','font-size':'12'}
            ).add_to(m)
        prev = (lat, lon)

    filename = f"traceroute_{host.replace('.','_')}.html"
    m.save(filename)
    print(f"✅ Map saved: {filename}")
