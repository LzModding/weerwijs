"""
WeerWijs – Python weeradvies tool

Reflectie:
- Wat ging goed?
- Wat was lastig?
- Wat zou je verbeteren?
"""

from weather_client import geocode_place, fetch_forecast
from advice import make_advice
from utils import ensure_output_dir, save_json, ask_int
from datetime import datetime


def main():
    print("=== WeerWijs ===")
    # TODO: vraag plaatsnaam (default: Amsterdam)
    plaats = input("plaatsnaam: ")
    if plaats == "":
        plaats = "Amsterdam"

    # TODO: vraag aantal uren vooruit (default 6, min 1, max 24)
    hours = ask_int("aantal uren vooruit: ",1,1,24)

    # TODO: geocode plaats + foutafhandeling
    geocode = geocode_place(plaats)
    if geocode == None:
        print("Geen geldig gebied.")
        exit(3)
    print()

    # TODO: haal forecast op
    forecast = fetch_forecast(geocode["latitude"],geocode["longitude"],hours)
    # TODO: toon output
    for i in forecast["hours"]:
        ti = i["time"].split(":")
        ts = int(ti[0]) + 1
        print("over " + str(ts) + " uur kans op regen "+ str(i["precip_prob"]) +"% " +
              str(i["temp"]) + " Celsius en de windkracht is " + str(i["wind"]))

    # TODO: maak advies
    print(make_advice(forecast))
    # TODO: sla JSON op in output/
    ensure_output_dir("output")
    save_json("output/weer.json",forecast)
    exit()




if __name__ == "__main__":
    main()
