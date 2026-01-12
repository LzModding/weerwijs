def make_advice(forecast: dict) -> str:
    """
    Simple rules:
    - rain if any hour precip_prob >= 50
    - cold if current temp < 5
    - windy if any hour wind > 35
    """
    current_temp = float(forecast["current"].get("temperature_2m", 0.0))
    hours = forecast.get("hours", [])

    max_rain = max((h["precip_prob"] for h in hours), default=0)
    max_wind = max((h["wind"] for h in hours), default=0.0)

    msgs = []
    if max_rain >= 50:
        msgs.append("Neem regenjas mee (kans op regen hoog).")
    if current_temp < 5:
        msgs.append("Koud: neem een warme jas.")
    if max_wind > 35:
        msgs.append("Veel wind: extra opletten op de fiets.")

    if not msgs:
        return "Prima weer. Gewoon gaan."
    return " ".join(msgs)
