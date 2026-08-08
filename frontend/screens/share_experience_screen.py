import flet as ft


def share_experience_screen(page: ft.Page, navigate):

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
                    on_click=lambda e: navigate("post_details"),
                ),

                ft.Text(
                    "Share Experience",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color="#263522",
                ),

                ft.Container(expand=True),
            ]
        ),
    )

    # -------------------------------------------------
    # Intro
    # -------------------------------------------------

    intro = ft.Container(
        width=390,
        padding=16,
        bgcolor="#EAF2E3",
        border_radius=16,
        content=ft.Row(
            [
                ft.Text(
                    "🌱",
                    size=28,
                ),

                ft.Column(
                    [
                        ft.Text(
                            "Your experience can help others",
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color="#31572C",
                        ),

                        ft.Text(
                            "Tell other farmers what happened when you tried it.",
                            size=10,
                            color="#5C6657",
                        ),
                    ],
                    spacing=3,
                    expand=True,
                ),
            ],
            spacing=10,
        ),
    )

    # -------------------------------------------------
    # Method
    # -------------------------------------------------

    method_field = ft.TextField(
        label="What did you try?",
        hint_text="Example: Drip irrigation for tomatoes",
        width=390,
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
        text_size=13,
    )

    # -------------------------------------------------
    # Crop
    # -------------------------------------------------

    crop_dropdown = ft.Dropdown(
        label="Crop",
        hint_text="Select crop",
        width=390,
        options=[
            ft.DropdownOption("Tomato"),
            ft.DropdownOption("Onion"),
            ft.DropdownOption("Wheat"),
            ft.DropdownOption("Rice"),
            ft.DropdownOption("Soybean"),
            ft.DropdownOption("Cotton"),
            ft.DropdownOption("Maize"),
            ft.DropdownOption("Other"),
        ],
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
    )

    # -------------------------------------------------
    # Result
    # -------------------------------------------------

    result_dropdown = ft.Dropdown(
        label="How did it work?",
        hint_text="Select result",
        width=390,
        options=[
            ft.DropdownOption("Very successful"),
            ft.DropdownOption("Worked well"),
            ft.DropdownOption("Average"),
            ft.DropdownOption("Did not work"),
        ],
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
    )

    # -------------------------------------------------
    # Cost
    # -------------------------------------------------

    cost_field = ft.TextField(
        label="Approximate cost",
        hint_text="Example: ₹18,000 per acre",
        width=390,
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
        text_size=13,
    )

    # -------------------------------------------------
    # Result Description
    # -------------------------------------------------

    result_field = ft.TextField(
        label="What happened?",
        hint_text=(
            "Tell farmers about the result, benefits, "
            "problems or anything you learned..."
        ),
        width=390,
        min_lines=5,
        max_lines=8,
        multiline=True,
        border_radius=14,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
        text_size=13,
    )

    # -------------------------------------------------
    # Recommendation
    # -------------------------------------------------

    recommendation_field = ft.TextField(
        label="Would you recommend it?",
        hint_text="Example: Yes, especially for farms with limited water.",
        width=390,
        min_lines=2,
        max_lines=4,
        multiline=True,
        border_radius=14,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
        text_size=13,
    )

    # -------------------------------------------------
    # Rating
    # -------------------------------------------------

    rating_title = ft.Text(
        "YOUR EXPERIENCE RATING",
        size=10,
        weight=ft.FontWeight.BOLD,
        color="#7A8275",
        width=390,
    )

    selected_rating = {"value": 0}

    rating_text = ft.Text(
        "Tap a rating",
        size=11,
        color="#7A8275",
    )

    rating_buttons = []

    def select_rating(value):

        selected_rating["value"] = value

        for index, button in enumerate(rating_buttons):
            if index < value:
                button.icon_color = "#E5A93D"
            else:
                button.icon_color = "#BFC6B8"

        rating_text.value = f"{value}/5 — " + (
            "Very useful"
            if value >= 4
            else "Could be better"
        )

        page.update()

    for i in range(1, 6):

        button = ft.IconButton(
            icon=ft.Icons.STAR,
            icon_color="#BFC6B8",
            icon_size=27,
            on_click=lambda e, value=i: select_rating(value),
        )

        rating_buttons.append(button)

    rating_row = ft.Row(
        rating_buttons,
        spacing=2,
    )

    # -------------------------------------------------
    # Submit
    # -------------------------------------------------

    def submit_experience(e):

        valid = True

        fields = [
            method_field,
            crop_dropdown,
            result_dropdown,
            result_field,
        ]

        for field in fields:
            field.error_text = None

        if not method_field.value:
            method_field.error_text = "Tell us what you tried"
            valid = False

        if not crop_dropdown.value:
            crop_dropdown.error_text = "Select a crop"
            valid = False

        if not result_dropdown.value:
            result_dropdown.error_text = "Select the result"
            valid = False

        if not result_field.value:
            result_field.error_text = "Share your experience"
            valid = False

        if not valid:
            page.update()
            return

        page.snack_bar = ft.SnackBar(
            content=ft.Text(
                "🌱 Experience shared with the community!"
            )
        )

        page.snack_bar.open = True

        page.update()

    submit_button = ft.Container(
        width=390,
        height=58,
        bgcolor="#4F772D",
        border_radius=15,
        alignment=ft.Alignment(0, 0),
        content=ft.Row(
            [
                ft.Icon(
                    ft.Icons.SEND_OUTLINED,
                    color="#FFFFFF",
                    size=21,
                ),

                ft.Text(
                    "Share With Farmers",
                    size=17,
                    weight=ft.FontWeight.BOLD,
                    color="#FFFFFF",
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=8,
        ),
        on_click=submit_experience,
    )

    # -------------------------------------------------
    # Main Content
    # -------------------------------------------------

    body = ft.Column(
        [
            header,

            ft.Container(height=12),

            intro,

            ft.Container(height=18),

            ft.Text(
                "WHAT DID YOU TRY?",
                size=10,
                weight=ft.FontWeight.BOLD,
                color="#7A8275",
                width=390,
            ),

            ft.Container(height=9),

            method_field,

            ft.Container(height=12),

            crop_dropdown,

            ft.Container(height=12),

            result_dropdown,

            ft.Container(height=12),

            cost_field,

            ft.Container(height=18),

            ft.Text(
                "YOUR EXPERIENCE",
                size=10,
                weight=ft.FontWeight.BOLD,
                color="#7A8275",
                width=390,
            ),

            ft.Container(height=9),

            result_field,

            ft.Container(height=12),

            recommendation_field,

            ft.Container(height=18),

            rating_title,

            ft.Container(height=7),

            rating_row,

            rating_text,

            ft.Container(height=20),

            submit_button,

            ft.Container(height=25),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    return body