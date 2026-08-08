import flet as ft


def method_details_screen(page: ft.Page):

    page.bgcolor = "#F7F9F2"
    page.padding = 0

    # -------------------------------------------------
    # Sample method data
    # -------------------------------------------------

    method = {
        "farmer": "Ramesh Patil",
        "location": "Nashik, Maharashtra",
        "crop": "Onion",
        "title": "Low-cost onion farming method",
        "description": (
            "A farming method I tested on 2 acres during the "
            "2026 onion season. The goal was to reduce water "
            "usage while maintaining good crop quality."
        ),
        "result": "+18%",
        "result_label": "Yield improvement",
        "farm_size": "2 acres",
        "duration": "105 days",
        "water": "-22%",
        "cost": "₹38,500 / acre",
        "tried": "127 farmers",
    }

    # -------------------------------------------------
    # Back button
    # -------------------------------------------------

    top_bar = ft.Container(
        height=65,
        padding=ft.Padding.symmetric(horizontal=12),
        content=ft.Row(
            [
                ft.IconButton(
                    icon=ft.Icons.ARROW_BACK,
                    icon_color="#31572C",
                    icon_size=25,
                    on_click=lambda e: print("Go back"),
                ),

                ft.Text(
                    "Farming Method",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color="#263522",
                ),

                ft.Container(expand=True),

                ft.IconButton(
                    icon=ft.Icons.BOOKMARK_BORDER,
                    icon_color="#31572C",
                    icon_size=24,
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Farmer information
    # -------------------------------------------------

    farmer_card = ft.Container(
        width=390,
        padding=15,
        bgcolor="#FFFFFF",
        border_radius=16,
        border=ft.Border.all(1, "#E1E6DC"),
        content=ft.Row(
            [
                ft.Container(
                    content=ft.Text(
                        "👨‍🌾",
                        size=27,
                    ),
                    width=52,
                    height=52,
                    alignment=ft.Alignment(0, 0),
                    bgcolor="#EEF4E8",
                    border_radius=26,
                ),

                ft.Column(
                    [
                        ft.Text(
                            method["farmer"],
                            size=16,
                            weight=ft.FontWeight.BOLD,
                            color="#263522",
                        ),
                        ft.Text(
                            method["location"],
                            size=13,
                            color="#7A8275",
                        ),
                    ],
                    spacing=3,
                ),

                ft.Container(expand=True),

                ft.Container(
                    content=ft.Text(
                        "✓ Verified",
                        size=11,
                        weight=ft.FontWeight.BOLD,
                        color="#4F772D",
                    ),
                    padding=ft.Padding.symmetric(
                        horizontal=10,
                        vertical=6,
                    ),
                    bgcolor="#EAF2E3",
                    border_radius=15,
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Title section
    # -------------------------------------------------

    title_section = ft.Container(
        width=390,
        padding=ft.Padding.only(
            top=20,
            bottom=5,
        ),
        content=ft.Column(
            [
                ft.Container(
                    content=ft.Text(
                        "🌱  ONION",
                        size=12,
                        weight=ft.FontWeight.BOLD,
                        color="#4F772D",
                    ),
                    padding=ft.Padding.symmetric(
                        horizontal=11,
                        vertical=6,
                    ),
                    bgcolor="#EAF2E3",
                    border_radius=15,
                ),

                ft.Container(height=10),

                ft.Text(
                    method["title"],
                    size=27,
                    weight=ft.FontWeight.BOLD,
                    color="#263522",
                ),

                ft.Container(height=8),

                ft.Text(
                    method["description"],
                    size=15,
                    color="#5C6657",
                    height=1.4,
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Results
    # -------------------------------------------------

    result_card = ft.Container(
        width=390,
        padding=18,
        bgcolor="#EAF2E3",
        border_radius=16,
        content=ft.Column(
            [
                ft.Text(
                    "RESULT FROM ORIGINAL FARM",
                    size=11,
                    weight=ft.FontWeight.BOLD,
                    color="#6B755F",
                ),

                ft.Container(height=8),

                ft.Row(
                    [
                        ft.Column(
                            [
                                ft.Text(
                                    method["result"],
                                    size=28,
                                    weight=ft.FontWeight.BOLD,
                                    color="#31572C",
                                ),
                                ft.Text(
                                    method["result_label"],
                                    size=12,
                                    color="#5C6657",
                                ),
                            ],
                            spacing=2,
                        ),

                        ft.Container(expand=True),

                        ft.Column(
                            [
                                ft.Text(
                                    method["water"],
                                    size=22,
                                    weight=ft.FontWeight.BOLD,
                                    color="#31572C",
                                ),
                                ft.Text(
                                    "Water usage",
                                    size=12,
                                    color="#5C6657",
                                ),
                            ],
                            spacing=2,
                            horizontal_alignment=ft.CrossAxisAlignment.END,
                        ),
                    ]
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Method information
    # -------------------------------------------------

    info_card = ft.Container(
        width=390,
        padding=18,
        bgcolor="#FFFFFF",
        border_radius=16,
        border=ft.Border.all(1, "#E1E6DC"),
        content=ft.Column(
            [
                ft.Text(
                    "METHOD INFORMATION",
                    size=11,
                    weight=ft.FontWeight.BOLD,
                    color="#7A8275",
                ),

                ft.Container(height=12),

                ft.Row(
                    [
                        ft.Column(
                            [
                                ft.Text(
                                    "Farm size",
                                    size=12,
                                    color="#7A8275",
                                ),
                                ft.Text(
                                    method["farm_size"],
                                    size=16,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                            ],
                            spacing=3,
                        ),

                        ft.Container(expand=True),

                        ft.Column(
                            [
                                ft.Text(
                                    "Duration",
                                    size=12,
                                    color="#7A8275",
                                ),
                                ft.Text(
                                    method["duration"],
                                    size=16,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                            ],
                            spacing=3,
                        ),
                    ]
                ),

                ft.Container(height=15),

                ft.Row(
                    [
                        ft.Column(
                            [
                                ft.Text(
                                    "Estimated cost",
                                    size=12,
                                    color="#7A8275",
                                ),
                                ft.Text(
                                    method["cost"],
                                    size=16,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                            ],
                            spacing=3,
                        ),

                        ft.Container(expand=True),

                        ft.Column(
                            [
                                ft.Text(
                                    "Community",
                                    size=12,
                                    color="#7A8275",
                                ),
                                ft.Text(
                                    method["tried"],
                                    size=16,
                                    weight=ft.FontWeight.BOLD,
                                    color="#4F772D",
                                ),
                            ],
                            spacing=3,
                            horizontal_alignment=ft.CrossAxisAlignment.END,
                        ),
                    ]
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Farming steps
    # -------------------------------------------------

    steps_card = ft.Container(
        width=390,
        padding=18,
        bgcolor="#FFFFFF",
        border_radius=16,
        border=ft.Border.all(1, "#E1E6DC"),
        content=ft.Column(
            [
                ft.Text(
                    "HOW IT WAS DONE",
                    size=11,
                    weight=ft.FontWeight.BOLD,
                    color="#7A8275",
                ),

                ft.Container(height=15),

                ft.Row(
                    [
                        ft.Container(
                            content=ft.Text(
                                "1",
                                color="#FFFFFF",
                                weight=ft.FontWeight.BOLD,
                            ),
                            width=30,
                            height=30,
                            alignment=ft.Alignment(0, 0),
                            bgcolor="#4F772D",
                            border_radius=15,
                        ),

                        ft.Column(
                            [
                                ft.Text(
                                    "Prepare the soil",
                                    size=15,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                                ft.Text(
                                    "Prepare the field 10 days before planting.",
                                    size=12,
                                    color="#7A8275",
                                ),
                            ],
                            spacing=3,
                            expand=True,
                        ),
                    ]
                ),

                ft.Container(height=15),

                ft.Row(
                    [
                        ft.Container(
                            content=ft.Text(
                                "2",
                                color="#FFFFFF",
                                weight=ft.FontWeight.BOLD,
                            ),
                            width=30,
                            height=30,
                            alignment=ft.Alignment(0, 0),
                            bgcolor="#4F772D",
                            border_radius=15,
                        ),

                        ft.Column(
                            [
                                ft.Text(
                                    "Plant with spacing",
                                    size=15,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                                ft.Text(
                                    "Maintain 10–12 cm spacing between plants.",
                                    size=12,
                                    color="#7A8275",
                                ),
                            ],
                            spacing=3,
                            expand=True,
                        ),
                    ]
                ),

                ft.Container(height=15),

                ft.Row(
                    [
                        ft.Container(
                            content=ft.Text(
                                "3",
                                color="#FFFFFF",
                                weight=ft.FontWeight.BOLD,
                            ),
                            width=30,
                            height=30,
                            alignment=ft.Alignment(0, 0),
                            bgcolor="#4F772D",
                            border_radius=15,
                        ),

                        ft.Column(
                            [
                                ft.Text(
                                    "Controlled irrigation",
                                    size=15,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                                ft.Text(
                                    "Water only when soil moisture drops.",
                                    size=12,
                                    color="#7A8275",
                                ),
                            ],
                            spacing=3,
                            expand=True,
                        ),
                    ]
                ),

                ft.Container(height=15),

                ft.Row(
                    [
                        ft.Container(
                            content=ft.Text(
                                "4",
                                color="#FFFFFF",
                                weight=ft.FontWeight.BOLD,
                            ),
                            width=30,
                            height=30,
                            alignment=ft.Alignment(0, 0),
                            bgcolor="#4F772D",
                            border_radius=15,
                        ),

                        ft.Column(
                            [
                                ft.Text(
                                    "Record the result",
                                    size=15,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                                ft.Text(
                                    "Measure yield and water usage after harvest.",
                                    size=12,
                                    color="#7A8275",
                                ),
                            ],
                            spacing=3,
                            expand=True,
                        ),
                    ]
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Community validation
    # -------------------------------------------------

    community_card = ft.Container(
        width=390,
        padding=18,
        bgcolor="#FFFFFF",
        border_radius=16,
        border=ft.Border.all(1, "#E1E6DC"),
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Icon(
                            ft.Icons.GROUP_OUTLINED,
                            color="#4F772D",
                            size=24,
                        ),
                        ft.Text(
                            "Community trials",
                            size=18,
                            weight=ft.FontWeight.BOLD,
                            color="#263522",
                        ),
                    ],
                    spacing=8,
                ),

                ft.Container(height=8),

                ft.Text(
                    "127 farmers have tried this method.",
                    size=14,
                    color="#5C6657",
                ),

                ft.Container(height=12),

                ft.Row(
                    [
                        ft.Container(
                            content=ft.Text(
                                "✓ 91 successful",
                                size=12,
                                weight=ft.FontWeight.BOLD,
                                color="#4F772D",
                            ),
                            padding=ft.Padding.symmetric(
                                horizontal=10,
                                vertical=7,
                            ),
                            bgcolor="#EAF2E3",
                            border_radius=15,
                        ),

                        ft.Container(
                            content=ft.Text(
                                "↗ 72% success rate",
                                size=12,
                                weight=ft.FontWeight.BOLD,
                                color="#49616A",
                            ),
                            padding=ft.Padding.symmetric(
                                horizontal=10,
                                vertical=7,
                            ),
                            bgcolor="#E8F0F2",
                            border_radius=15,
                        ),
                    ],
                    spacing=8,
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Try method button
    # -------------------------------------------------

    try_button = ft.Container(
        width=390,
        height=58,
        alignment=ft.Alignment(0, 0),
        bgcolor="#4F772D",
        border_radius=15,
        content=ft.Row(
            [
                ft.Icon(
                    ft.Icons.VOLUNTEER_ACTIVISM,
                    color="#FFFFFF",
                    size=22,
                ),
                ft.Text(
                    "Try This Method",
                    size=18,
                    weight=ft.FontWeight.BOLD,
                    color="#FFFFFF",
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=8,
        ),
        on_click=lambda e: print("Method selected"),
    )

    # -------------------------------------------------
    # Main content
    # -------------------------------------------------

    body = ft.Column(
        [
            top_bar,
            farmer_card,
            title_section,
            result_card,
            info_card,
            steps_card,
            community_card,
            ft.Container(height=10),
            try_button,
            ft.Container(height=25),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    return body