from traceroute_runner import run_traceroute, parse_traceroute
from geo_locator import get_location, is_public_ip
from map_plotter import plot_route

def main():
    host = "www.flipkart.com"  # Change target if needed
    print(f"Running traceroute to {host}...")

    output = run_traceroute(host)
    if not output:
        print("No traceroute output, exiting")
        return

    hops = parse_traceroute(output)
    print(f"Total hops found: {len(hops)}")

    # Get location for each hop
    enriched_hops = []
    for hop in hops:
        ip, rtt = hop['ip'], hop['rtt']
        loc = get_location(ip)
        if loc:
            enriched_hops.append({
                'ip': ip,
                'rtt': rtt,
                'lat': loc[0],
                'lon': loc[1],
                'city': loc[2],
                'country': loc[3]
            })
        else:
            # Mark private IPs as internal network, optional: assign dummy coords
            if not is_public_ip(ip):
                enriched_hops.append({
                    'ip': ip,
                    'rtt': rtt,
                    'lat': None,  # Could assign previous public hop lat/lon if desired
                    'lon': None,
                    'city': "Private IP",
                    'country': "Internal Network"
                })

    # Plot map
    plot_route(enriched_hops, host, marker_every=2)

if __name__ == "__main__":
    main()
