
def get_smart_recommendations(category, condition):
    """
    Generate category- and condition-based waste recommendations.

    The condition is supplied by the dashboard. It should not be
    treated as independently verified image recognition.
    """

    category = str(category).lower().strip()
    condition = str(condition).strip().lower()

    # Normalize the condition received from the dashboard.
    condition_aliases = {
        "clean and dry": "clean",
        "clean": "clean",
        "wet or food/oil-soiled": "contaminated",
        "wet": "contaminated",
        "contaminated": "contaminated",
        "food/oil-soiled": "contaminated",
        "condition uncertain": "unknown",
        "unknown": "unknown"
    }

    condition_key = condition_aliases.get(condition, "unknown")

    # Recommendations are based on material category and supplied condition.
    guidance = {

        "paper": {
            "clean": (
                "Reuse Opportunities: Turn usable sheets into rough notebooks, "
                "shopping lists, bookmarks, gift tags, or paper-craft material. "
                "Use both sides before recycling.",

                "Recycling Guidance: Keep paper clean, dry, and separate from "
                "plastic or food waste. Remove non-paper attachments where "
                "practical and send it to a local paper collection service.",

                "Disposal Guidance: If the paper is no longer reusable, check "
                "local collection rules. Keep rejected paper out of clean "
                "recyclables and use the appropriate residual waste stream."
            ),

            "contaminated": (
                "Reuse Opportunities: Avoid using food- or oil-soiled paper "
                "for notebooks, crafts, or items that may contact food. "
                "Only reuse unaffected, clean sections.",

                "Recycling Guidance: Wet, greasy, or food-soiled paper may "
                "not be accepted in regular paper recycling. Separate clean "
                "sections and check local recycler requirements.",

                "Disposal Guidance: Place rejected or heavily soiled paper "
                "in the appropriate local residual waste stream. Do not mix "
                "it with clean recyclable paper."
            ),

            "unknown": (
                "Reuse Opportunities: Inspect the sheet for visible stains, "
                "tears, or moisture. Use clean sections for notes, labels, "
                "or simple craft projects.",

                "Recycling Guidance: Keep the material separate until its "
                "condition is checked. Recycle only if it meets local paper "
                "collection requirements.",

                "Disposal Guidance: If it is unsuitable for reuse or "
                "recycling, follow local residual waste collection guidance."
            )
        },

        "cardboard": {
            "clean": (
                "Reuse Opportunities: Convert sturdy boxes into drawer "
                "organisers, storage trays, desk organisers, protective "
                "packaging, or dividers.",

                "Recycling Guidance: Remove plastic wrapping and excessive "
                "tape where practical. Flatten the cardboard and keep it "
                "clean and dry for collection.",

                "Disposal Guidance: Send unusable but accepted cardboard "
                "through the local paper/cardboard collection stream. "
                "Follow local rules for any rejected material."
            ),

            "contaminated": (
                "Reuse Opportunities: Avoid reusing heavily stained or "
                "food-soiled cardboard for storage. Clean, unaffected "
                "sections may still be suitable for craft or protective use.",

                "Recycling Guidance: Separate clean sections from wet, "
                "greasy, or food-soiled parts. Contaminated cardboard may "
                "not be accepted by regular recyclers.",

                "Disposal Guidance: Use the appropriate local waste stream "
                "for rejected cardboard. Do not mix heavily soiled pieces "
                "with clean recyclable cardboard."
            ),

            "unknown": (
                "Reuse Opportunities: Check whether the box is sturdy, dry, "
                "and free from visible stains. Suitable pieces can become "
                "storage dividers, trays, or packaging inserts.",

                "Recycling Guidance: Remove unnecessary tape and plastic. "
                "Keep the cardboard separate until its condition and local "
                "recycling acceptance are confirmed.",

                "Disposal Guidance: If the material cannot be reused or "
                "accepted for recycling, follow local waste collection rules."
            )
        },

        "plastic": {
            "clean": (
                "Reuse Opportunities: Suitable, intact containers can be "
                "used for organising stationery, storing non-food items, "
                "or small household storage. Reuse only where the material "
                "is safe and appropriate.",

                "Recycling Guidance: Check the recycling symbol and plastic "
                "type. Empty the item, remove detachable non-plastic parts "
                "where practical, and verify local acceptance.",

                "Disposal Guidance: Send recyclable plastic through the "
                "designated collection stream. If the item is not accepted, "
                "follow local residual waste guidance."
            ),

            "contaminated": (
                "Reuse Opportunities: Do not reuse contaminated packaging "
                "for food or personal-care storage. Consider non-food reuse "
                "only if it can be safely cleaned and remains suitable.",

                "Recycling Guidance: Check whether the material can be "
                "cleaned safely and whether the local recycler accepts it. "
                "Some contaminated plastics cannot enter regular recycling.",

                "Disposal Guidance: If safe cleaning or recycling is not "
                "possible, use the appropriate local waste collection stream."
            ),

            "unknown": (
                "Reuse Opportunities: Inspect the item for cracks, residue, "
                "or deformation. If it is suitable, consider stationery "
                "storage or organising small non-food items.",

                "Recycling Guidance: Identify the plastic type using its "
                "recycling label, then check whether local facilities "
                "accept that type.",

                "Disposal Guidance: Keep unidentified or rejected plastic "
                "separate and follow local waste collection instructions."
            )
        },

        "glass": {
            "clean": (
                "Reuse Opportunities: Intact jars and bottles can become "
                "storage containers, desk organisers, or decorative "
                "containers when properly cleaned and suitable.",

                "Recycling Guidance: Separate accepted glass containers "
                "from other waste. Check local rules for lids, labels, "
                "coloured glass, and collection requirements.",

                "Disposal Guidance: If the glass is not accepted for "
                "recycling, use an appropriate local collection facility. "
                "Never put loose broken glass into ordinary waste."
            ),

            "contaminated": (
                "Reuse Opportunities: Reuse only intact containers that "
                "can be safely and thoroughly cleaned. Avoid reuse if "
                "unknown or hazardous residues may be present.",

                "Recycling Guidance: Check whether the glass type and "
                "contents are accepted by the local recycler. Follow "
                "their cleaning and separation requirements.",

                "Disposal Guidance: For rejected or potentially hazardous "
                "glass, follow local specialist collection instructions. "
                "Do not handle broken glass directly."
            ),

            "unknown": (
                "Reuse Opportunities: First establish whether the item "
                "is intact and suitable for reuse. Intact jars may be "
                "useful for non-food storage.",

                "Recycling Guidance: Identify the glass item and verify "
                "that its type is accepted by local recycling facilities.",

                "Disposal Guidance: Keep damaged or unidentified glass "
                "separate and ask an adult to follow the appropriate "
                "local collection guidance."
            )
        },

        "metal": {
            "clean": (
                "Reuse Opportunities: Suitable metal containers can become "
                "desk organisers, stationery holders, or storage containers. "
                "Avoid items with sharp edges.",

                "Recycling Guidance: Separate accepted metal items from "
                "general waste. Remove non-metal attachments where practical "
                "and check local collection requirements.",

                "Disposal Guidance: Send rejected metal through an "
                "appropriate authorised collection facility rather than "
                "mixing it with general recyclables."
            ),

            "contaminated": (
                "Reuse Opportunities: Avoid reusing metal items containing "
                "unknown residues or substances. Reuse only after their "
                "contents and suitability are established.",

                "Recycling Guidance: Check local requirements for painted, "
                "coated, or contaminated metal. Do not attempt to clean "
                "items containing unknown hazardous residues.",

                "Disposal Guidance: Use an appropriate collection facility "
                "for contaminated or rejected metal. Ask an adult for "
                "help with potentially hazardous items."
            ),

            "unknown": (
                "Reuse Opportunities: Inspect the item for rust, sharp "
                "edges, coatings, or residue. Suitable intact items may "
                "be useful as non-food organisers.",

                "Recycling Guidance: Identify the metal type where possible "
                "and check whether the local recycler accepts it.",

                "Disposal Guidance: Keep unidentified or unsuitable metal "
                "separate and follow local collection guidance."
            )
        },

        "trash": {
            "clean": (
                "Reuse Opportunities: Identify whether the item contains "
                "usable parts. Suitable components may become organisers, "
                "craft materials, or replacement parts.",

                "Recycling Guidance: Separate identifiable materials such "
                "as paper, plastic, glass, and metal. Check each material's "
                "local recycling acceptance separately.",

                "Disposal Guidance: Place only the non-reusable and "
                "non-recyclable remainder in the appropriate residual "
                "waste stream."
            ),

            "contaminated": (
                "Reuse Opportunities: Avoid direct reuse of contaminated "
                "items. Separate only components that can be handled "
                "safely and are suitable for reuse.",

                "Recycling Guidance: Do not mix contaminated materials "
                "with clean recyclables. Separate components only when "
                "their material and condition are known.",

                "Disposal Guidance: Follow local waste-handling guidance "
                "for contaminated or mixed waste. Seek adult assistance "
                "if the material may be hazardous."
            ),

            "unknown": (
                "Reuse Opportunities: Inspect the item to identify its "
                "materials and any reusable components before deciding "
                "on a suitable second use.",

                "Recycling Guidance: Separate identifiable recyclable "
                "materials where practical and check local acceptance "
                "requirements.",

                "Disposal Guidance: Keep unidentified waste separate "
                "until its material and condition are understood. "
                "Follow local waste collection instructions."
            )
        }
    }

    # Use general mixed-waste guidance for unrecognised categories.
    selected = guidance.get(
        category,
        guidance["trash"]
    )[condition_key]

    return {
        "reusable": selected[0],
        "recyclable": selected[1],
        "damaged": selected[2]
    }
