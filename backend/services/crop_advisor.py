CROP_RULES = {
    "Black Soil": {
        "Kharif": {
            "cotton": 95,
            "soybean": 92,
            "sugarcane": 88,
            "groundnut": 82,
            "maize": 80
        },
        "Rabi": {
            "wheat": 95,
            "chickpea": 90,
            "safflower": 85,
            "onion": 82,
            "vegetables": 80
        },
        "Summer": {
            "groundnut": 88,
            "maize": 85,
            "vegetables": 82,
            "sunflower": 80
        }
    },

    "Red Soil": {
        "Kharif": {
            "groundnut": 92,
            "cotton": 82,
            "millet": 90,
            "maize": 85,
            "soybean": 80
        },
        "Rabi": {
            "chickpea": 90,
            "wheat": 82,
            "groundnut": 78,
            "vegetables": 80
        },
        "Summer": {
            "groundnut": 88,
            "vegetables": 85,
            "millet": 82
        }
    },

    "Alluvial Soil": {
        "Kharif": {
            "rice": 94,
            "maize": 90,
            "sugarcane": 88,
            "vegetables": 85
        },
        "Rabi": {
            "wheat": 95,
            "rice": 90,
            "chickpea": 88,
            "mustard": 85
        },
        "Summer": {
            "maize": 88,
            "vegetables": 90,
            "watermelon": 85
        }
    },

    "Loamy Soil": {
        "Kharif": {
            "vegetables": 95,
            "maize": 92,
            "soybean": 88,
            "groundnut": 85
        },
        "Rabi": {
            "wheat": 94,
            "chickpea": 90,
            "potato": 88,
            "vegetables": 92
        },
        "Summer": {
            "vegetables": 95,
            "maize": 88,
            "watermelon": 85
        }
    }
}


IRRIGATION_BONUS = {
    "Drip Irrigation": 5,
    "Sprinkler": 3,
    "Flood Irrigation": 0,
    "Rainfed": -5
}


def get_crop_recommendations(
    soil_type: str,
    irrigation_type: str,
    season: str,
    current_crop: str | None = None
):

    soil_data = CROP_RULES.get(soil_type)

    if not soil_data:
        return []

    season_data = soil_data.get(season)

    if not season_data:
        return []

    irrigation_bonus = IRRIGATION_BONUS.get(
        irrigation_type,
        0
    )

    recommendations = []

    for crop, base_score in season_data.items():

        score = base_score + irrigation_bonus

        if current_crop and crop.lower() == current_crop.lower():
            score -= 10

        score = max(0, min(100, score))

        reason = (
            f"{crop.title()} is well suited for "
            f"{soil_type.lower()} during the {season.lower()} season."
        )

        if irrigation_bonus > 0:
            reason += (
                f" Your {irrigation_type.lower()} system "
                f"improves its suitability."
            )

        recommendations.append({
            "crop": crop.title(),
            "suitability": score,
            "reason": reason
        })

    recommendations.sort(
        key=lambda item: item["suitability"],
        reverse=True
    )

    return recommendations[:5]