
def get_smart_recommendations(category, condition):
    category = category.lower().strip()

    guidance = {
        "paper": {
            "clean": (
                "Reuse for notes, drawing, or craft projects.",
                "Keep clean and dry paper separate for recycling.",
                "Place unusable paper in the appropriate local waste stream."
            ),
            "contaminated": (
                "Avoid reusing heavily contaminated paper.",
                "Check local recycling rules; food- or oil-soiled paper "
                "may not be accepted.",
                "Use the appropriate residual waste stream if it cannot "
                "be recycled."
            ),
            "unknown": (
                "Check whether the paper can be reused.",
                "Keep it separate until its condition is checked.",
                "Follow local waste collection guidance."
            )
        },
        "cardboard": {
            "clean": (
                "Reuse boxes for storage or packaging.",
                "Flatten clean, dry cardboard for recycling.",
                "Discard unusable pieces according to local guidelines."
            ),
            "contaminated": (
                "Avoid reusing heavily soiled cardboard.",
                "Check whether the local recycler accepts the material.",
                "Use the appropriate residual waste stream if rejected."
            ),
            "unknown": (
                "Inspect the cardboard before reuse.",
                "Keep it separate until its condition is checked.",
                "Follow local collection guidance."
            )
        },
        "plastic": {
            "clean": (
                "Consider reusing the item if it is safe and suitable.",
                "Check its resin type and local recycling acceptance.",
                "Use the appropriate waste collection stream."
            ),
            "contaminated": (
                "Avoid reusing contaminated packaging for food.",
                "Check whether it can be cleaned and accepted for recycling.",
                "Dispose of rejected material according to local rules."
            ),
            "unknown": (
                "Check the item and its recycling label.",
                "Verify local recycling acceptance.",
                "Use the appropriate collection stream."
            )
        },
        "glass": {
            "clean": (
                "Reuse intact containers where appropriate.",
                "Separate accepted glass for recycling.",
                "Handle damaged glass only through suitable local collection."
            ),
            "contaminated": (
                "Check whether the container can be safely cleaned.",
                "Follow local glass recycling requirements.",
                "Use an appropriate collection method for rejected glass."
            ),
            "unknown": (
                "Check whether the glass item is intact.",
                "Verify that its type is accepted by your local recycler.",
                "Follow local disposal guidance."
            )
        },
        "metal": {
            "clean": (
                "Reuse suitable containers or metal objects.",
                "Separate accepted metal for recycling.",
                "Use the designated metal collection stream."
            ),
            "contaminated": (
                "Do not reuse items with unsafe residues.",
                "Check local requirements for contaminated metal.",
                "Use an appropriate collection facility."
            ),
            "unknown": (
                "Check the item's material and condition.",
                "Verify local metal recycling acceptance.",
                "Follow local disposal guidance."
            )
        },
        "trash": {
            "clean": (
                "Check whether any component can be reused.",
                "Separate identifiable recyclable materials.",
                "Place non-recyclable residue in the appropriate stream."
            ),
            "contaminated": (
                "Avoid direct reuse of contaminated material.",
                "Separate recyclable components only when safe.",
                "Follow local waste handling instructions."
            ),
            "unknown": (
                "Inspect the item to identify its materials.",
                "Separate recyclable components where possible.",
                "Follow local waste collection guidance."
            )
        }
    }

    condition_key = {
        "Clean and dry": "clean",
        "Wet or food/oil-soiled": "contaminated",
        "Condition uncertain": "unknown"
    }.get(condition, "unknown")

    selected = guidance.get(
        category, guidance["trash"]
    )[condition_key]

    return {
        "reusable": selected[0],
        "recyclable": selected[1],
        "damaged": selected[2]
    }
