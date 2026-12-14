# strip() and lower() let "Summer" match "summer"

season = input("What season are you inquiring about: ").strip().lower()
plant_type = input("What plant type are you inquiring about: ").strip().lower()


def flower_and_season_advice(season, plant_type):
    """Print gardening advice for a season and a plant type.

    season: e.g. "summer" or "winter",
    plant_type: e.g. "flower" or "vegetable"
    """
    if season == "summer":
        print("Water your plants regularly and provide some shade.\n")
    elif season == "winter":
        print("Protect your plants from frost with covers.\n")
    else:
        print("No advice for this season.\n")
    if plant_type == "flower":
        print("Use fertiliser to encourage blooms.")
    elif plant_type == "vegetable":
        print("Keep an eye out for pests!")
    else:
        print("No advice for this type of plant.")


flower_and_season_advice(season, plant_type)
