import flet as ft


def create_method_screen(page: ft.Page):

    page.bgcolor = "#F7F9F2"
    page.padding = 0

    # -------------------------------------------------
    # Fields
    # -------------------------------------------------

    crop_dropdown = ft.Dropdown(
        label="Crop",
        hint_text="What crop is this for?",
        width=390,
        options=[
            ft.DropdownOption("Rice"),
            ft.DropdownOption("Wheat"),
            ft.DropdownOption("Cotton"),
            ft.DropdownOption("Onion"),
            ft.DropdownOption("Tomato"),
            ft.DropdownOption("Soybean"),
            ft.DropdownOption("Sugarcane"),
            ft.DropdownOption("Other"),
        ],
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
        text_size=16,
    )

    title_field = ft.TextField(
        label="Method title",
        hint_text="Example: Low-water onion farming",
        width=390,
        height=60,
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        text_size=16,
        bgcolor="#FFFFFF",
    )

    description_field = ft.TextField(
        label="Tell us about your method",
        hint_text=(
            "What did you do differently? "
            "What problem were you trying to solve?"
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

    cost_field = ft.TextField(
        label="Approximate cost",
        hint_text="Example: ₹35,000 per acre",
        width=390,
        height=60,
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        text_size=16,
        bgcolor="#FFFFFF",
    )

    yield_field = ft.TextField(
        label="Result / yield",
        hint_text="Example: 18% higher yield",
        width=390,
        height=60,
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        text_size=16,
        bgcolor="#FFFFFF",
    )

    # -------------------------------------------------
    # Photo upload area
    # -------------------------------------------------

    photo_area = ft.Container(
        width=390,
        height=115,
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
                    "Add crop photos",
                    size=14,
                    weight=ft.FontWeight.BOLD,
                    color="#31572C",
                ),
                ft.Text(
                    "Photos help other farmers understand your method",
                    size=11,
                    color="#7A8275",
                    text_align=ft.TextAlign.CENTER,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=5,
        ),
    )

    # -------------------------------------------------
    # Submit
    # -------------------------------------------------

    def publish_method(e):

        if not crop_dropdown.value:
            crop_dropdown.error_text = "Select a crop"
            page.update()
            return

        if not title_field.value:
            title_field.error_text = "Add a title"
            page.update()
            return

        if not description_field.value:
            description_field.error_text = "Tell us about your method"
            page.update()
            return

        print("Method published")

    publish_button = ft.Container(
        width=390,
        height=58,
        bgcolor="#4F772D",
        border_radius=15,
        alignment=ft.Alignment(0, 0),
        content=ft.Row(
            [
                ft.Icon(
                    ft.Icons.PUBLISH,
                    color="#FFFFFF",
                    size=21,
                ),
                ft.Text(
                    "Publish Method",
                    size=18,
                    weight=ft.FontWeight.BOLD,
                    color="#FFFFFF",
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=8,
        ),
        on_click=publish_method,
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
                    "Share Your Knowledge",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color="#263522",
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Intro
    # -------------------------------------------------

    intro = ft.Container(
        width=390,
        padding=18,
        bgcolor="#EAF2E3",
        border_radius=15,
        content=ft.Row(
            [
                ft.Text(
                    "🌱",
                    size=32,
                ),
                ft.Column(
                    [
                        ft.Text(
                            "Help another farmer",
                            size=16,
                            weight=ft.FontWeight.BOLD,
                            color="#31572C",
                        ),
                        ft.Text(
                            "Share what worked on your farm.",
                            size=13,
                            color="#5C6657",
                        ),
                    ],
                    spacing=3,
                    expand=True,
                ),
            ],
            spacing=12,
        ),
    )

    # -------------------------------------------------
    # Main content
    # -------------------------------------------------

    body = ft.Column(
        [
            header,

            intro,

            ft.Container(height=18),

            crop_dropdown,

            ft.Container(height=12),

            title_field,

            ft.Container(height=12),

            description_field,

            ft.Container(height=12),

            ft.Text(
                "OPTIONAL DETAILS",
                size=11,
                weight=ft.FontWeight.BOLD,
                color="#7A8275",
                width=390,
            ),

            ft.Container(height=8),

            cost_field,

            ft.Container(height=12),

            yield_field,

            ft.Container(height=15),

            photo_area,

            ft.Container(height=20),

            publish_button,

            ft.Container(height=25),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    return body