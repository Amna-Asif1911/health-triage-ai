from utils.constants import LOCATIONS


# =====================================
# EXTRACT LOCATION
# =====================================

def extract_location(text):

    text = text.lower()

    # Priority locations
    if "islamabad" in text:

        return "Islamabad"

    elif "f6" in text:

        return "F6 Islamabad"

    elif "f7" in text:

        return "F7 Islamabad"

    elif "f8" in text:

        return "F8 Islamabad"

    elif "g6" in text:

        return "G6 Islamabad"

    elif "g7" in text:

        return "G7 Islamabad"

    elif "g8" in text:

        return "G8 Islamabad"

    # Generic matching
    for location in LOCATIONS:

        if location in text:

            return location.title()

    return "Unknown"