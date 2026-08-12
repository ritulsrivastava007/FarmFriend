import flet as ft
import httpx


async def crop_advisor_screen(page: ft.Page, navigate):

    page.bgcolor = "#F7F9F2"
    page.padding = 0

    # -------------------------------------------------
    # Header
    # -------------------------------------------------

    header = ft.Container(
        height=65,
        padding=ft.Padding.symmetric(horizontal=12),
        bgcolor="#FFFFFF",
        content=ft.Row(
            [
                ft.IconButton(
                    icon=ft.Icons.ARROW_BACK,
                    icon_color="#31572C",
                    icon_size=25,
                    on_click=lambda e: navigate("home"),
                ),

                ft.Column(
                    [
                        ft.Text(
                            "FarmFriend",
                            size=11,
                            color="#7A8275",
                        ),
                        ft.Text(
                            "Crop Advisor",
                            size=20,
                            weight=ft.FontWeight.BOLD,
                            color="#263522",
                        ),
                    ],
                    spacing=1,
                ),

                ft.Container(expand=True),

                ft.Container(
                    content=ft.Icon(
                        ft.Icons.AUTO_AWESOME,
                        color="#4F772D",
                        size=21,
                    ),
                    width=38,
                    height=38,
                    alignment=ft.Alignment(0, 0),
                    bgcolor="#EAF2E3",
                    border_radius=19,
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Farm Information
    # -------------------------------------------------

    farm_info = ft.Container(
        width=390,
        padding=16,
        bgcolor="#EAF2E3",
        border_radius=16,
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Column(
                            [
                                ft.Text(
                                    "YOUR FARM",
                                    size=10,
                                    weight=ft.FontWeight.BOLD,
                                    color="#6B755F",
                                ),
                                ft.Text(
                                    "Nashik, Maharashtra",
                                    size=16,
                                    weight=ft.FontWeight.BOLD,
                                    color="#31572C",
                                ),
                            ],
                            spacing=3,
                            expand=True,
                        ),

                        ft.Icon(
                            ft.Icons.LOCATION_ON_OUTLINED,
                            color="#4F772D",
                            size=23,
                        ),
                    ]
                ),

                ft.Container(height=10),

                ft.Row(
                    [
                        ft.Text(
                            "3 acres",
                            size=11,
                            color="#5C6657",
                        ),

                        ft.Text(
                            "•",
                            color="#7A8275",
                        ),

                        ft.Text(
                            "Kharif 2026",
                            size=11,
                            color="#5C6657",
                        ),

                        ft.Text(
                            "•",
                            color="#7A8275",
                        ),

                        ft.Text(
                            "Black soil",
                            size=11,
                            color="#5C6657",
                        ),
                    ],
                    spacing=6,
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Weather Card
    # -------------------------------------------------

    weather_card = ft.Container(
        width=390,
        padding=16,
        bgcolor="#FFFFFF",
        border_radius=16,
        border=ft.Border.all(1, "#E1E6DC"),
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Text(
                            "TODAY'S CONDITIONS",
                            size=10,
                            weight=ft.FontWeight.BOLD,
                            color="#7A8275",
                        ),

                        ft.Container(expand=True),

                        ft.Text(
                            "Nashik",
                            size=10,
                            color="#7A8275",
                        ),
                    ]
                ),

                ft.Container(height=10),

                ft.Row(
                    [
                        ft.Text(
                            "🌦️",
                            size=38,
                        ),

                        ft.Column(
                            [
                                ft.Text(
                                    "27°C",
                                    size=25,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                                ft.Text(
                                    "Partly cloudy",
                                    size=11,
                                    color="#5C6657",
                                ),
                            ],
                            spacing=1,
                            expand=True,
                        ),

                        ft.Column(
                            [
                                ft.Text(
                                    "Rain",
                                    size=10,
                                    color="#7A8275",
                                ),
                                ft.Text(
                                    "65%",
                                    size=14,
                                    weight=ft.FontWeight.BOLD,
                                    color="#31572C",
                                ),
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.END,
                            spacing=2,
                        ),
                    ],
                    spacing=12,
                ),

                ft.Container(height=12),

                ft.Row(
                    [
                        ft.Column(
                            [
                                ft.Text(
                                    "Humidity",
                                    size=9,
                                    color="#7A8275",
                                ),
                                ft.Text(
                                    "72%",
                                    size=11,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                            ],
                            expand=True,
                        ),

                        ft.Column(
                            [
                                ft.Text(
                                    "Wind",
                                    size=9,
                                    color="#7A8275",
                                ),
                                ft.Text(
                                    "14 km/h",
                                    size=11,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                            ],
                            expand=True,
                        ),

                        ft.Column(
                            [
                                ft.Text(
                                    "Soil",
                                    size=9,
                                    color="#7A8275",
                                ),
                                ft.Text(
                                    "Moist",
                                    size=11,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                            ],
                            expand=True,
                        ),
                    ]
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Advisor Summary
    # -------------------------------------------------

    advisor_summary = ft.Container(
        width=390,
        padding=17,
        bgcolor="#31572C",
        border_radius=17,
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Text(
                            "✨",
                            size=25,
                        ),

                        ft.Column(
                            [
                                ft.Text(
                                    "FarmFriend recommendation",
                                    size=14,
                                    weight=ft.FontWeight.BOLD,
                                    color="#FFFFFF",
                                ),

                                ft.Text(
                                    "Based on your farm conditions",
                                    size=10,
                                    color="#DCE8D4",
                                ),
                            ],
                            spacing=2,
                            expand=True,
                        ),
                    ],
                    spacing=10,
                ),

                ft.Container(height=12),

                ft.Text(
                    "Soybean looks like a strong match for "
                    "your farm this season.",
                    size=15,
                    weight=ft.FontWeight.BOLD,
                    color="#FFFFFF",
                ),

                ft.Container(height=6),

                ft.Text(
                    "Your soil type, expected rainfall and current "
                    "seasonal conditions make it a suitable option.",
                    size=11,
                    color="#DCE8D4",
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Recommended Crops
    # -------------------------------------------------

    recommended_crops = [
        {
            "emoji": "🌱",
            "crop": "Soybean",
            "score": "92%",
            "reason": "Good rainfall + suitable soil",
        },
        {
            "emoji": "🌽",
            "crop": "Maize",
            "score": "86%",
            "reason": "Good seasonal conditions",
        },
        {
            "emoji": "🥜",
            "crop": "Groundnut",
            "score": "78%",
            "reason": "Moderate water requirement",
        },
    ]

    def recommendation_card(crop):

        return ft.Container(
            width=390,
            padding=14,
            bgcolor="#FFFFFF",
            border_radius=15,
            border=ft.Border.all(1, "#E1E6DC"),
            content=ft.Row(
                [
                    ft.Container(
                        content=ft.Text(
                            crop["emoji"],
                            size=25,
                        ),
                        width=50,
                        height=50,
                        alignment=ft.Alignment(0, 0),
                        bgcolor="#EEF4E8",
                        border_radius=14,
                    ),

                    ft.Column(
                        [
                            ft.Text(
                                crop["crop"],
                                size=14,
                                weight=ft.FontWeight.BOLD,
                                color="#263522",
                            ),

                            ft.Text(
                                crop["reason"],
                                size=10,
                                color="#7A8275",
                            ),
                        ],
                        spacing=3,
                        expand=True,
                    ),

                    ft.Column(
                        [
                            ft.Text(
                                crop["score"],
                                size=17,
                                weight=ft.FontWeight.BOLD,
                                color="#4F772D",
                            ),

                            ft.Text(
                                "match",
                                size=9,
                                color="#7A8275",
                            ),
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.END,
                        spacing=1,
                    ),
                ],
                spacing=10,
            ),
        )

    # -------------------------------------------------
    # Crops To Avoid
    # -------------------------------------------------

    avoid_card = ft.Container(
        width=390,
        padding=16,
        bgcolor="#FFF8ED",
        border_radius=15,
        border=ft.Border.all(1, "#F0E2C7"),
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Text(
                            "⚠️",
                            size=23,
                        ),

                        ft.Text(
                            "Crops to consider carefully",
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color="#6D5225",
                        ),
                    ],
                    spacing=8,
                ),

                ft.Container(height=8),

                ft.Text(
                    "Cotton",
                    size=13,
                    weight=ft.FontWeight.BOLD,
                    color="#4A3A1C",
                ),

                ft.Text(
                    "Higher water demand and increased pest risk "
                    "under the expected conditions.",
                    size=10,
                    color="#806B45",
                ),

                ft.Container(height=10),

                ft.Text(
                    "Rice",
                    size=13,
                    weight=ft.FontWeight.BOLD,
                    color="#4A3A1C",
                ),

                ft.Text(
                    "May require more reliable water availability "
                    "than your farm currently has.",
                    size=10,
                    color="#806B45",
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Disclaimer
    # -------------------------------------------------

    disclaimer = ft.Container(
        width=390,
        padding=13,
        bgcolor="#F0F4EC",
        border_radius=13,
        content=ft.Row(
            [
                ft.Icon(
                    ft.Icons.INFO_OUTLINE,
                    color="#6B755F",
                    size=19,
                ),

                ft.Text(
                    "Recommendations are estimates based on available "
                    "weather, soil and seasonal information.",
                    size=9,
                    color="#6B755F",
                    expand=True,
                ),
            ],
            spacing=8,
        ),
    )

    # -------------------------------------------------
    # Main Content
    # -------------------------------------------------

    body = ft.Column(
        [
            header,

            ft.Container(height=12),

            farm_info,

            ft.Container(height=12),

            weather_card,

            ft.Container(height=14),

            advisor_summary,

            ft.Container(height=20),

            ft.Row(
                [
                    ft.Text(
                        "RECOMMENDED FOR YOU",
                        size=11,
                        weight=ft.FontWeight.BOLD,
                        color="#7A8275",
                    ),

                    ft.Container(expand=True),

                    ft.Text(
                        "This season",
                        size=10,
                        color="#4F772D",
                    ),
                ],
                width=390,
            ),

            ft.Container(height=10),

            *[
                recommendation_card(crop)
                for crop in recommended_crops
            ],

            ft.Container(height=18),

            avoid_card,

            ft.Container(height=12),

            disclaimer,

            ft.Container(height=25),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    return body