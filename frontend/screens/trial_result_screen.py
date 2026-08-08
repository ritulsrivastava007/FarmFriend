import flet as ft


def trial_result_screen(page: ft.Page):

    page.bgcolor = "#F7F9F2"
    page.padding = 0

    # -------------------------------------------------
    # Input fields
    # -------------------------------------------------

    yield_field = ft.TextField(
        label="Your yield",
        hint_text="Example: 7.5 tonnes",
        width=390,
        height=60,
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        text_size=16,
        bgcolor="#FFFFFF",
    )

    cost_field = ft.TextField(
        label="Total farming cost",
        hint_text="Example: ₹42,000",
        width=390,
        height=60,
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        text_size=16,
        bgcolor="#FFFFFF",
    )

    water_field = ft.TextField(
        label="Water used",
        hint_text="Example: 18,000 litres",
        width=390,
        height=60,
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        text_size=16,
        bgcolor="#FFFFFF",
    )

    notes_field = ft.TextField(
        label="What did you learn?",
        hint_text=(
            "What worked? What didn't? "
            "What would you change next time?"
        ),
        width=390,
        min_lines=4,
        max_lines=6,
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        text_size=15,
        bgcolor="#FFFFFF",
    )

    # -------------------------------------------------
    # Rating
    # -------------------------------------------------

    rating_text = ft.Text(
        "Not selected",
        size=13,
        color="#7A8275",
    )

    selected_rating = {"value": 0}

    def select_rating(value):

        selected_rating["value"] = value

        rating_text.value = f"{value}/5 — " + (
            "Not useful"
            if value == 1
            else "Needs improvement"
            if value == 2
            else "Okay"
            if value == 3
            else "Very useful"
            if value == 4
            else "Excellent"
        )

        rating_text.color = "#4F772D"

        page.update()

    rating_buttons = ft.Row(
        [
            ft.IconButton(
                icon=ft.Icons.STAR_BORDER,
                icon_color="#B7BEAE",
                icon_size=30,
                on_click=lambda e, v=i: select_rating(v),
            )
            for i in range(1, 6)
        ],
        spacing=3,
    )

    # -------------------------------------------------
    # Photo section
    # -------------------------------------------------

    photo_area = ft.Container(
        width=390,
        height=110,
        bgcolor="#FFFFFF",
        border_radius=14,
        border=ft.Border.all(1, "#D8DED2"),
        alignment=ft.Alignment(0, 0),
        content=ft.Column(
            [
                ft.Icon(
                    ft.Icons.ADD_A_PHOTO_OUTLINED,
                    size=30,
                    color="#4F772D",
                ),
                ft.Text(
                    "Add harvest photos",
                    size=14,
                    weight=ft.FontWeight.BOLD,
                    color="#31572C",
                ),
                ft.Text(
                    "Optional — photos strengthen your report",
                    size=11,
                    color="#7A8275",
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=4,
        ),
    )

    # -------------------------------------------------
    # Submit
    # -------------------------------------------------

    def submit_result(e):

        if not yield_field.value:
            yield_field.error_text = "Enter your yield"
            page.update()
            return

        if selected_rating["value"] == 0:
            rating_text.value = "Please rate this method"
            rating_text.color = "#A05A2C"
            page.update()
            return

        print("Trial result submitted")

    submit_button = ft.Container(
        width=390,
        height=60,
        bgcolor="#4F772D",
        border_radius=15,
        alignment=ft.Alignment(0, 0),
        content=ft.Row(
            [
                ft.Icon(
                    ft.Icons.CHECK_CIRCLE_OUTLINE,
                    color="#FFFFFF",
                    size=23,
                ),
                ft.Text(
                    "Submit Farm Report",
                    size=18,
                    weight=ft.FontWeight.BOLD,
                    color="#FFFFFF",
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=8,
        ),
        on_click=submit_result,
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
                    "My Farm Report",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color="#263522",
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Trial summary
    # -------------------------------------------------

    trial_card = ft.Container(
        width=390,
        padding=18,
        bgcolor="#EAF2E3",
        border_radius=16,
        content=ft.Column(
            [
                ft.Text(
                    "YOUR TRIAL",
                    size=11,
                    weight=ft.FontWeight.BOLD,
                    color="#6B755F",
                ),

                ft.Container(height=8),

                ft.Text(
                    "Low-cost onion farming method",
                    size=18,
                    weight=ft.FontWeight.BOLD,
                    color="#31572C",
                ),

                ft.Container(height=6),

                ft.Text(
                    "Adapted from Ramesh Patil • Nashik",
                    size=12,
                    color="#5C6657",
                ),

                ft.Container(height=12),

                ft.Row(
                    [
                        ft.Text(
                            "🌱 Onion",
                            size=12,
                            color="#4F772D",
                        ),
                        ft.Container(expand=True),
                        ft.Text(
                            "3 acres",
                            size=12,
                            color="#5C6657",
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

            trial_card,

            ft.Container(height=18),

            ft.Text(
                "YOUR RESULTS",
                size=11,
                weight=ft.FontWeight.BOLD,
                color="#7A8275",
                width=390,
            ),

            ft.Container(height=10),

            yield_field,

            ft.Container(height=12),

            cost_field,

            ft.Container(height=12),

            water_field,

            ft.Container(height=18),

            ft.Text(
                "HOW DID IT GO?",
                size=11,
                weight=ft.FontWeight.BOLD,
                color="#7A8275",
                width=390,
            ),

            ft.Container(height=8),

            ft.Text(
                "Rate this method",
                size=15,
                weight=ft.FontWeight.BOLD,
                color="#263522",
                width=390,
            ),

            rating_buttons,

            rating_text,

            ft.Container(height=18),

            notes_field,

            ft.Container(height=15),

            photo_area,

            ft.Container(height=20),

            submit_button,

            ft.Container(height=25),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    return body