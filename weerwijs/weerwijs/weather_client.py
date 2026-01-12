# weather_client.py
import json
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError


def _get_json(url: str, timeout: int = 10):
    req = Request(url, headers={"User-Agent": "WeerWijs/1.0"})
    with urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def geocode_place(place: str):
    params = urlencode({"name": place, "count": 1, "language": "nl", "format": "json"})
    url = f"https://geocoding-api.open-meteo.com/v1/search?{params}"

    try:
        data = _get_json(url)
        results = data.get("results") or []
        if not results:
            return None
        r = results[0]
        return {
            "name": r.get("name", place),
            "country": r.get("country", ""),
            "latitude": r["latitude"],
            "longitude": r["longitude"],
        }
    except (URLError, HTTPError, KeyError, ValueError):
        return None


def fetch_forecast(lat: float, lon: float, hours: int = 6):
    params = urlencode({
        "latitude": lat,
        "longitude": lon,
        "hourly": "temperature_2m,precipitation_probability,windspeed_10m",
        "current": "temperature_2m",
        "timezone": "Europe/Amsterdam"
    })
    url = f"https://api.open-meteo.com/v1/forecast?{params}"

    try:
        data = _get_json(url)
        current = data.get("current", {})
        h = data.get("hourly", {})
        times = h.get("time", [])
        temps = h.get("temperature_2m", [])
        probs = h.get("precipitation_probability", [])
        winds = h.get("windspeed_10m", [])

        rows = []
        n = min(hours, len(times), len(temps), len(probs), len(winds))
        for i in range(n):
            rows.append({
                "time": times[i][-5:],  # HH:MM
                "temp": float(temps[i]),
                "precip_prob": int(probs[i]) if probs[i] is not None else 0,
                "wind": float(winds[i]),
            })

        return {"current": current, "hours": rows}
    except (URLError, HTTPError, KeyError, ValueError):
        return None
