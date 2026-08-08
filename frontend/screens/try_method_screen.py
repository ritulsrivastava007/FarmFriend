import flet as ft


def try_method_screen(page: ft.Page):

    page.bgcolor = "#F7F9F2"
    page.padding = 0

    # -------------------------------------------------
    # Original method
    # -------------------------------------------------

    original_method = {
        "farmer": "Ramesh Patil",
        "crop": "Onion",
        "soil": "Black Soil",
        "water": "Moderate",
        "farm_size": "2 acres",
        "result": "+18% yield",
    }

    # -------------------------------------------------
    # Farmer's farm
    # -------------------------------------------------

    crop_dropdown = ft.Dropdown(
        label="Crop",
        value="Onion",
        width=390,
        options=[
            ft.DropdownOption("Rice"),
            ft.DropdownOption("Wheat"),
            ft.DropdownOption("Cotton"),
            ft.DropdownOption("Onion"),
            ft.DropdownOption("Tomato"),
            ft.DropdownOption("Soybean"),
            ft.DropdownOption("Sugarcane"),
        ],
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
        text_size=16,
    )

    soil_dropdown = ft.Dropdown(
        label="Your soil type",
        value="Black Soil",
        width=390,
        options=[
            ft.DropdownOption("Black Soil"),
            ft.DropdownOption("Red Soil"),
            ft.DropdownOption("Alluvial Soil"),
            ft.DropdownOption("Laterite Soil"),
            ft.DropdownOption("Other"),
        ],
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
        text_size=16,
    )

    water_dropdown = ft.Dropdown(
        label="Your water availability",
        value="Moderate",
        width=390,
        options=[
            ft.DropdownOption("Low"),
            ft.DropdownOption("Moderate"),
            ft.DropdownOption("Good"),
            ft.DropdownOption("Very Good"),
        ],
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
        text_size=16,
    )

    area_field = ft.TextField(
        label="Your farm size",
        value="3 acres",
        width=390,
        height=60,
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        text_size=16,
        bgcolor="#FFFFFF",
    )

    # -------------------------------------------------
    # AI comparison
    # -------------------------------------------------

    comparison_result = ft.Container(
        width=390,
        padding=18,
        bgcolor="#EAF2E3",
        border_radius=16,
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Icon(
                            ft.Icons.AUTO_AWESOME,
                            color="#4F772D",
                            size=23,
                        ),
                        ft.Text(
                            "FarmFriend analysis",
                            size=17,
                            weight=ft.FontWeight.BOLD,
                            color="#31572C",
                        ),
                    ],
                    spacing=8,
                ),

                ft.Container(height=10),

                ft.Text(
                    "Your farm is similar to the original farm.",
                    size=14,
                    color="#4F5A48",
                ),

                ft.Container(height=12),

                ft.Row(
                    [
                        ft.Column(
                            [
                                ft.Text(
                                    "SOIL",
                                    size=10,
                                    weight=ft.FontWeight.BOLD,
                                    color="#7A8275",
                                ),
                                ft.Text(
                                    "✓ Similar",
                                    size=14,
                                    weight=ft.FontWeight.BOLD,
                                    color="#4F772D",
                                ),
                            ],
                            spacing=3,
                        ),

                        ft.Container(expand=True),

                        ft.Column(
                            [
                                ft.Text(
                                    "WATER",
                                    size=10,
                                    weight=ft.FontWeight.BOLD,
                                    color="#7A8275",
                                ),
                                ft.Text(
                                    "✓ Similar",
                                    size=14,
                                    weight=ft.FontWeight.BOLD,
                                    color="#4F772D",
                                ),
                            ],
                            spacing=3,
                        ),

                        ft.Container(expand=True),

                        ft.Column(
                            [
                                ft.Text(
                                    "CROP",
                                    size=10,
                                    weight=ft.FontWeight.BOLD,
                                    color="#7A8275",
                                ),
                                ft.Text(
                                    "✓ Same",
                                    size=14,
                                    weight=ft.FontWeight.BOLD,
                                    color="#4F772D",
                                ),
                            ],
                            spacing=3,
                        ),
                    ]
                ),

                ft.Container(height=14),

                ft.Row(
                    [
                        ft.Text(
                            "Suitability",
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color="#31572C",
                        ),
                        ft.Container(expand=True),
                        ft.Text(
                            "86%",
                            size=23,
                            weight=ft.FontWeight.BOLD,
                            color="#31572C",
                        ),
                    ]
                ),

                ft.Container(
                    height=7,
                    bgcolor="#D6E5CB",
                    border_radius=5,
                    content=ft.Container(
                        width=290,
                        bgcolor="#4F772D",
                        border_radius=5,
                    ),
                ),

                ft.Container(height=8),

                ft.Text(
                    "FarmFriend recommends adapting the irrigation "
                    "schedule to your available water.",
                    size=12,
                    color="#5C6657",
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Adaptation field
    # -------------------------------------------------

    adaptation_field = ft.TextField(
        label="What will you change?",
        hint_text=(
            "Example: I will use irrigation every 3 days "
            "instead of every 2 days."
        ),
        width=390,
        min_lines=3,
        max_lines=5,
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        text_size=15,
        bgcolor="#FFFFFF",
    )

    # -------------------------------------------------
    # Start trial
    # -------------------------------------------------

    def start_trial(e):

        if not adaptation_field.value:
            adaptation_field.error_text = (
                "Tell us how you will adapt this method."
            )
            page.update()
            return

        print("Trial started")

    trial_button = ft.Container(
        width=390,
        height=60,
        bgcolor="#4F772D",
        border_radius=15,
        alignment=ft.Alignment(0, 0),
        content=ft.Row(
            [
                ft.Icon(
                    ft.Icons.FORK_RIGHT,
                    color="#FFFFFF",
                    size=23,
                ),
                ft.Text(
                    "Start My Trial",
                    size=18,
                    weight=ft.FontWeight.BOLD,
                    color="#FFFFFF",
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=8,
        ),
        on_click=start_trial,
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
                    on_click=lambda e: print("Go back"),
                ),
                ft.Text(
                    "Try & Adapt",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color="#263522",
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Original method card
    # -------------------------------------------------

    original_card = ft.Container(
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
                            "🌱",
                            size=28,
                        ),
                        ft.Column(
                            [
                                ft.Text(
                                    "Original Method",
                                    size=11,
                                    weight=ft.FontWeight.BOLD,
                                    color="#7A8275",
                                ),
                                ft.Text(
                                    "Low-cost onion farming",
                                    size=17,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                            ],
                            spacing=2,
                            expand=True,
                        ),
                    ],
                    spacing=10,
                ),

                ft.Container(height=12),

                ft.Row(
                    [
                        ft.Text(
                            "By Ramesh Patil",
                            size=12,
                            color="#7A8275",
                        ),
                        ft.Container(expand=True),
                        ft.Text(
                            "✓ +18% yield",
                            size=12,
                            weight=ft.FontWeight.BOLD,
                            color="#4F772D",
                        ),
                    ]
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

            original_card,

            ft.Container(height=15),

            ft.Text(
                "MAKE IT YOUR OWN",
                size=11,
                weight=ft.FontWeight.BOLD,
                color="#7A8275",
                width=390,
            ),

            ft.Container(height=10),

            crop_dropdown,

            ft.Container(height=12),

            soil_dropdown,

            ft.Container(height=12),

            water_dropdown,

            ft.Container(height=12),

            area_field,

            ft.Container(height=15),

            comparison_result,

            ft.Container(height=18),

            adaptation_field,

            ft.Container(height=20),

            trial_button,

            ft.Container(height=25),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    return body