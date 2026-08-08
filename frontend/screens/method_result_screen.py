import flet as ft


def method_result_screen(page: ft.Page, navigate):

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
                    "Share Your Experience",
                    size=19,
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
        padding=17,
        bgcolor="#EAF2E3",
        border_radius=15,
        content=ft.Row(
            [
                ft.Text(
                    "🌱",
                    size=30,
                ),

                ft.Column(
                    [
                        ft.Text(
                            "You tried this method!",
                            size=15,
                            weight=ft.FontWeight.BOLD,
                            color="#31572C",
                        ),

                        ft.Text(
                            "Your experience can help other farmers.",
                            size=11,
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

    method_card = ft.Container(
        width=390,
        padding=16,
        bgcolor="#FFFFFF",
        border_radius=15,
        border=ft.Border.all(1, "#E1E6DC"),
        content=ft.Column(
            [
                ft.Text(
                    "METHOD YOU TRIED",
                    size=10,
                    weight=ft.FontWeight.BOLD,
                    color="#7A8275",
                ),

                ft.Container(height=7),

                ft.Row(
                    [
                        ft.Text(
                            "💧",
                            size=27,
                        ),

                        ft.Column(
                            [
                                ft.Text(
                                    "Drip irrigation for tomatoes",
                                    size=14,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),

                                ft.Text(
                                    "Shared by Suresh Kumar",
                                    size=10,
                                    color="#7A8275",
                                ),
                            ],
                            spacing=2,
                            expand=True,
                        ),
                    ],
                    spacing=10,
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Result selector
    # -------------------------------------------------

    result_dropdown = ft.Dropdown(
        label="How did it work?",
        hint_text="Select your result",
        width=390,
        options=[
            ft.DropdownOption("Very helpful"),
            ft.DropdownOption("Helpful"),
            ft.DropdownOption("No major change"),
            ft.DropdownOption("Did not work"),
        ],
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
    )

    # -------------------------------------------------
    # Duration
    # -------------------------------------------------

    duration_dropdown = ft.Dropdown(
        label="How long did you try it?",
        hint_text="Select duration",
        width=390,
        options=[
            ft.DropdownOption("Less than 1 week"),
            ft.DropdownOption("1–2 weeks"),
            ft.DropdownOption("2–4 weeks"),
            ft.DropdownOption("1–3 months"),
            ft.DropdownOption("More than 3 months"),
        ],
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
    )

    # -------------------------------------------------
    # Experience
    # -------------------------------------------------

    experience = ft.TextField(
        label="Tell other farmers about your experience",
        hint_text=(
            "What changed? What worked? "
            "What should other farmers know?"
        ),
        width=390,
        min_lines=5,
        max_lines=8,
        multiline=True,
        border_radius=14,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
        text_size=14,
    )

    # -------------------------------------------------
    # Result details
    # -------------------------------------------------

    result_details = ft.TextField(
        label="Optional result details",
        hint_text=(
            "Example: Used 30% less water, "
            "better crop growth..."
        ),
        width=390,
        min_lines=3,
        max_lines=5,
        multiline=True,
        border_radius=14,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
        text_size=13,
    )

    # -------------------------------------------------
    # Photo
    # -------------------------------------------------

    photo_box = ft.Container(
        width=390,
        height=105,
        bgcolor="#FFFFFF",
        border_radius=14,
        border=ft.Border.all(1, "#D8DED2"),
        alignment=ft.Alignment(0, 0),
        content=ft.Row(
            [
                ft.Icon(
                    ft.Icons.ADD_A_PHOTO_OUTLINED,
                    color="#4F772D",
                    size=28,
                ),

                ft.Column(
                    [
                        ft.Text(
                            "Add a result photo",
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color="#31572C",
                        ),

                        ft.Text(
                            "Optional — show your crop or field",
                            size=10,
                            color="#7A8275",
                        ),
                    ],
                    spacing=3,
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=10,
        ),
    )

    # -------------------------------------------------
    # Submit
    # -------------------------------------------------

    def submit_result(e):

        result_dropdown.error_text = None
        duration_dropdown.error_text = None
        experience.error_text = None

        valid = True

        if not result_dropdown.value:
            result_dropdown.error_text = "Select your result"
            valid = False

        if not duration_dropdown.value:
            duration_dropdown.error_text = "Select the duration"
            valid = False

        if not experience.value or not experience.value.strip():
            experience.error_text = "Please share your experience"
            valid = False

        if not valid:
            page.update()
            return

        page.snack_bar = ft.SnackBar(
            content=ft.Text(
                "🌱 Your farming experience has been shared!"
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
                    ft.Icons.CHECK_CIRCLE_OUTLINE,
                    color="#FFFFFF",
                    size=22,
                ),

                ft.Text(
                    "Share My Result",
                    size=17,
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
    # Main Content
    # -------------------------------------------------

    body = ft.Column(
        [
            header,

            ft.Container(height=12),

            intro,

            ft.Container(height=14),

            method_card,

            ft.Container(height=14),

            result_dropdown,

            ft.Container(height=12),

            duration_dropdown,

            ft.Container(height=12),

            experience,

            ft.Container(height=12),

            result_details,

            ft.Container(height=14),

            photo_box,

            ft.Container(height=20),

            submit_button,

            ft.Container(height=25),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    return body