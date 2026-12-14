season = input("What season are you inquiring about: ").strip().lower()
plant_type = input("What plant type are you inquiring about: ").strip().lower()


def flower_and_season_advice(season, plant_type):
    """Create a program to give advice on flowers depending on seasons."""
    # Determine advice based on the season
    if season == "summer":
        print("Water your plants regularly and provide some shade.\n")
    elif season == "winter":
        print("Protect your plants from frost with covers.\n")
    else:
        print("No advice for this season.\n")
    # Determine advice based on the plant type
    if plant_type == "flower":
        print("Use fertiliser to encourage blooms.")
    elif plant_type == "vegetable":
        print("Keep an eye out for pests!")
    else:
        print("No advice for this type of plant.")


flower_and_season_advice(season, plant_type)
