import requests
import ipaddress

def is_public_ip(ip: str):
    try:
        return ipaddress.ip_address(ip).is_global
    except:
        return False

def get_location(ip: str):
    """
    Get lat/lon, city, country.
    Returns tuple: (lat, lon, city, country) or None
    """
    try:
        if not is_public_ip(ip):
            # Private IP, return None for now
            return None
        url = f"http://ip-api.com/json/{ip}"
        response = requests.get(url, timeout=5).json()
        if response.get("status") == "success":
            return (response["lat"], response["lon"], response["city"], response["country"])
    except:
        return None
    return None
