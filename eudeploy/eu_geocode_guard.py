"""EUAddress Guard helpers (EU upgrade for geopy-eu, MIT upstream)."""
import math

EU27 = {
    "AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR",
    "HU", "IE", "IT", "LV", "LT", "LU", "MT", "NL", "PL", "PT", "RO", "SK",
    "SI", "ES", "SE",
}

EU_BOX = {"south": 27.6, "west": -31.3, "north": 71.2, "east": 45.0}


def haversine_km(lat1, lon1, lat2, lon2):
    """Great-circle distance in km."""
    r = 6371.0088
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def in_eu_box(lat, lon):
    return (EU_BOX["south"] <= lat <= EU_BOX["north"]
            and EU_BOX["west"] <= lon <= EU_BOX["east"])


def validate_geocode(record, expected_city=None, max_km=50.0):
    """Return a list of issue codes for a geocoded EU address record."""
    issues = []
    code = str(record.get("country_code", "")).upper()
    if code not in EU27:
        issues.append("not_eu27")
    lat, lon = record.get("lat"), record.get("lon")
    if lat is None or lon is None:
        return issues + ["missing_coords"]
    if not in_eu_box(lat, lon):
        issues.append("outside_eu_box")
    coord = record.get("coord")
    if coord and "," in str(coord):
        try:
            lat_s, lon_s = str(coord).split(",", 1)
            if len(lat_s.split(".")[-1]) < 2 or len(lon_s.strip().split(".")[-1]) < 2:
                issues.append("low_precision")
        except ValueError:
            issues.append("bad_coord_format")
    if expected_city:
        d = haversine_km(lat, lon, expected_city["lat"], expected_city["lon"])
        if d > max_km:
            issues.append("far_from_city")
    return issues
