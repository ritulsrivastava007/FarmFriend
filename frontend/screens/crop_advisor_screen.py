import flet as ft


def crop_advisor_screen(page: ft.Page):

    page.bgcolor = "#F7F9F2"
    page.padding = 0

    # -------------------------------------------------
    # Crop recommendation card
    # -------------------------------------------------

    def crop_card(
        rank,
        emoji,
        crop,
        score,
        water,
        reason,
        warning=None,
    ):

        return ft.Container(
            width=390,
            padding=18,
            margin=ft.Margin.only(bottom=12),
            bgcolor="#FFFFFF",
            border_radius=16,
            border=ft.Border.all(1, "#E1E6DC"),
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Container(
                                content=ft.Text(
                                    str(rank),
                                    size=13,
                                    weight=ft.FontWeight.BOLD,
                                    color="#FFFFFF",
                                ),
                                width=28,
                                height=28,
                                alignment=ft.Alignment(0, 0),
                                bgcolor="#4F772D",
                                border_radius=14,
                            ),

                            ft.Text(
                                emoji,
                                size=30,
                            ),

                            ft.Column(
                                [
                                    ft.Text(
                                        crop,
                                        size=19,
                                        weight=ft.FontWeight.BOLD,
                                        color="#263522",
                                    ),
                                    ft.Text(
                                        reason,
                                        size=12,
                                        color="#7A8275",
                                    ),
                                ],
                                spacing=2,
                                expand=True,
                            ),

                            ft.Column(
                                [
                                    ft.Text(
                                        f"{score}%",
                                        size=22,
                                        weight=ft.FontWeight.BOLD,
                                        color="#4F772D",
                                    ),
                                    ft.Text(
                                        "match",
                                        size=10,
                                        color="#7A8275",
                                    ),
                                ],
                                spacing=0,
                                horizontal_alignment=ft.CrossAxisAlignment.END,
                            ),
                        ],
                        spacing=10,
                    ),

                    ft.Container(height=13),

                    ft.Row(
                        [
                            ft.Container(
                                content=ft.Text(
                                    f"💧 {water} water",
                                    size=11,
                                    color="#49616A",
                                ),
                                padding=ft.Padding.symmetric(
                                    horizontal=9,
                                    vertical=6,
                                ),
                                bgcolor="#E8F0F2",
                                border_radius=14,
                            ),

                            ft.Container(expand=True),

                            ft.Text(
                                "View analysis →",
                                size=12,
                                weight=ft.FontWeight.BOLD,
                                color="#4F772D",
                            ),
                        ]
                    ),

                    (
                        ft.Container(
                            margin=ft.Margin.only(top=12),
                            padding=10,
                            bgcolor="#F8F3E8",
                            border_radius=10,
                            content=ft.Row(
                                [
                                    ft.Icon(
                                        ft.Icons.WARNING_AMBER_OUTLINED,
                                        size=18,
                                        color="#8A6A28",
                                    ),
                                    ft.Text(
                                        warning,
                                        size=11,
                                        color="#6B5A2A",
                                        expand=True,
                                    ),
                                ],
                                spacing=7,
                            ),
                        )
                        if warning
                        else ft.Container()
                    ),
                ]
            ),
        )

    # -------------------------------------------------
    # Location / season
    # -------------------------------------------------

    location_card = ft.Container(
        width=390,
        padding=18,
        bgcolor="#EAF2E3",
        border_radius=16,
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Icon(
                            ft.Icons.LOCATION_ON_OUTLINED,
                            size=22,
                            color="#4F772D",
                        ),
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
                            spacing=2,
                            expand=True,
                        ),
                        ft.Text(
                            "Kharif 2026",
                            size=12,
                            weight=ft.FontWeight.BOLD,
                            color="#4F772D",
                        ),
                    ],
                    spacing=9,
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Weather summary
    # -------------------------------------------------

    weather_card = ft.Container(
        width=390,
        padding=18,
        bgcolor="#FFFFFF",
        border_radius=16,
        border=ft.Border.all(1, "#E1E6DC"),
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Text(
                            "🌦️",
                            size=27,
                        ),
                        ft.Column(
                            [
                                ft.Text(
                                    "Season outlook",
                                    size=17,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                                ft.Text(
                                    "Next 3–4 months",
                                    size=12,
                                    color="#7A8275",
                                ),
                            ],
                            spacing=2,
                            expand=True,
                        ),
                        ft.Container(
                            content=ft.Text(
                                "Moderate rain",
                                size=11,
                                weight=ft.FontWeight.BOLD,
                                color="#49616A",
                            ),
                            padding=ft.Padding.symmetric(
                                horizontal=9,
                                vertical=6,
                            ),
                            bgcolor="#E8F0F2",
                            border_radius=15,
                        ),
                    ],
                    spacing=9,
                ),

                ft.Container(height=18),

                ft.Row(
                    [
                        ft.Column(
                            [
                                ft.Text(
                                    "🌧",
                                    size=22,
                                ),
                                ft.Text(
                                    "Rainfall",
                                    size=11,
                                    color="#7A8275",
                                ),
                                ft.Text(
                                    "Moderate",
                                    size=13,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                            ],
                            spacing=2,
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        ),

                        ft.Container(expand=True),

                        ft.Column(
                            [
                                ft.Text(
                                    "🌡",
                                    size=22,
                                ),
                                ft.Text(
                                    "Temperature",
                                    size=11,
                                    color="#7A8275",
                                ),
                                ft.Text(
                                    "Above avg.",
                                    size=13,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                            ],
                            spacing=2,
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        ),

                        ft.Container(expand=True),

                        ft.Column(
                            [
                                ft.Text(
                                    "💧",
                                    size=22,
                                ),
                                ft.Text(
                                    "Water",
                                    size=11,
                                    color="#7A8275",
                                ),
                                ft.Text(
                                    "Moderate",
                                    size=13,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                            ],
                            spacing=2,
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                    ]
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # AI explanation
    # -------------------------------------------------

    ai_card = ft.Container(
        width=390,
        padding=17,
        bgcolor="#F0F4EC",
        border_radius=15,
        content=ft.Row(
            [
                ft.Container(
                    content=ft.Icon(
                        ft.Icons.AUTO_AWESOME,
                        color="#FFFFFF",
                        size=20,
                    ),
                    width=40,
                    height=40,
                    alignment=ft.Alignment(0, 0),
                    bgcolor="#4F772D",
                    border_radius=20,
                ),

                ft.Column(
                    [
                        ft.Text(
                            "Why these recommendations?",
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color="#31572C",
                        ),
                        ft.Text(
                            "FarmFriend compared your soil, water, "
                            "location and seasonal weather outlook.",
                            size=12,
                            color="#5C6657",
                        ),
                    ],
                    spacing=4,
                    expand=True,
                ),
            ],
            spacing=10,
        ),
    )

    # -------------------------------------------------
    # Header
    # -------------------------------------------------

    header = ft.Container(
        height=65,
        padding=ft.Padding.symmetric(horizontal=12),
        content=ft.Row(
            [
                ft.IconButton(
                    icon=ft.Icons.ARROW_BACK,
                    icon_color="#31572C",
                    icon_size=25,
                ),

                ft.Text(
                    "Crop Advisor",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color="#263522",
                ),

                ft.Container(expand=True),

                ft.IconButton(
                    icon=ft.Icons.REFRESH,
                    icon_color="#31572C",
                    icon_size=22,
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Main content
    # -------------------------------------------------

    body = ft.Column(
        [
            header,

            location_card,

            ft.Container(height=15),

            weather_card,

            ft.Container(height=18),

            ft.Text(
                "RECOMMENDED FOR YOUR FARM",
                size=11,
                weight=ft.FontWeight.BOLD,
                color="#7A8275",
                width=390,
            ),

            ft.Container(height=10),

            crop_card(
                1,
                "🫘",
                "Soybean",
                91,
                "Medium",
                "Good match for this season",
            ),

            crop_card(
                2,
                "🧅",
                "Onion",
                84,
                "Medium",
                "Suitable for your soil",
            ),

            crop_card(
                3,
                "🌾",
                "Wheat",
                72,
                "High",
                "Possible, but needs more water",
                "Water availability may become a problem.",
            ),

            ai_card,

            ft.Container(height=25),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    return body