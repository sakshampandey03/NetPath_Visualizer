import subprocess
import platform
import re

def run_traceroute(host: str, max_hops=30):
    system = platform.system().lower()
    cmd = ["tracert", "-h", str(max_hops), host] if "windows" in system else ["traceroute", "-m", str(max_hops), host]

    try:
        result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=300)
        print("Traceroute finished.")
        return result.stdout
    except subprocess.TimeoutExpired:
        print("Traceroute timed out!")
        return ""
    except Exception as e:
        print(f"Error running traceroute: {e}")
        return ""

def parse_traceroute(trace_output: str):
    """
    Extract IPs and RTT from traceroute output.
    Returns list of dicts: [{'ip': ip, 'rtt': rtt_ms}]
    """
    hops = []
    lines = trace_output.splitlines()
    ip_pattern = r"(\d{1,3}(?:\.\d{1,3}){3})"

    for line in lines:
        ips = re.findall(ip_pattern, line)
        rtt_values = re.findall(r"(\d+)\s*ms", line)
        rtt = sum([int(x) for x in rtt_values])/len(rtt_values) if rtt_values else None
        if ips:
            # Take the first IP per line
            hops.append({"ip": ips[0], "rtt": rtt})
    return hops
