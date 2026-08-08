import flet as ft


def create_post_screen(page: ft.Page, navigate):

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
                    on_click=lambda e: navigate("chat"),
                ),

                ft.Text(
                    "Create Post",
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
        border_radius=15,
        content=ft.Row(
            [
                ft.Text(
                    "🌱",
                    size=28,
                ),

                ft.Column(
                    [
                        ft.Text(
                            "Share with fellow farmers",
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color="#31572C",
                        ),

                        ft.Text(
                            "Ask a question, share a method, or post about your crop.",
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
    # Post Type
    # -------------------------------------------------

    selected_type = {
        "value": "Question"
    }

    question_button = ft.Container(
        padding=ft.Padding.symmetric(
            horizontal=14,
            vertical=9,
        ),
        bgcolor="#4F772D",
        border_radius=18,
        content=ft.Text(
            "❓ Question",
            size=11,
            weight=ft.FontWeight.BOLD,
            color="#FFFFFF",
        ),
    )

    experience_button = ft.Container(
        padding=ft.Padding.symmetric(
            horizontal=14,
            vertical=9,
        ),
        bgcolor="#EAF2E3",
        border_radius=18,
        content=ft.Text(
            "🌱 Experience",
            size=11,
            color="#31572C",
        ),
    )

    crop_update_button = ft.Container(
        padding=ft.Padding.symmetric(
            horizontal=14,
            vertical=9,
        ),
        bgcolor="#EAF2E3",
        border_radius=18,
        content=ft.Text(
            "🌾 Crop Update",
            size=11,
            color="#31572C",
        ),
    )

    post_type_section = ft.Container(
        width=390,
        padding=16,
        bgcolor="#FFFFFF",
        border_radius=15,
        border=ft.Border.all(1, "#E1E6DC"),
        content=ft.Column(
            [
                ft.Text(
                    "WHAT DO YOU WANT TO SHARE?",
                    size=10,
                    weight=ft.FontWeight.BOLD,
                    color="#7A8275",
                ),

                ft.Container(height=8),

                ft.Row(
                    [
                        question_button,
                        experience_button,
                        crop_update_button,
                    ],
                    spacing=7,
                    scroll=ft.ScrollMode.AUTO,
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Crop Selector
    # -------------------------------------------------

    crop_dropdown = ft.Dropdown(
        label="Crop",
        hint_text="Select your crop",
        width=390,
        options=[
            ft.DropdownOption("Tomato"),
            ft.DropdownOption("Onion"),
            ft.DropdownOption("Wheat"),
            ft.DropdownOption("Rice"),
            ft.DropdownOption("Soybean"),
            ft.DropdownOption("Cotton"),
            ft.DropdownOption("Sugarcane"),
            ft.DropdownOption("Other"),
        ],
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
    )

    # -------------------------------------------------
    # Location
    # -------------------------------------------------

    location_field = ft.TextField(
        label="Location",
        hint_text="Example: Nashik, Maharashtra",
        width=390,
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
        text_size=13,
    )

    # -------------------------------------------------
    # Title
    # -------------------------------------------------

    title_field = ft.TextField(
        label="Post title",
        hint_text="Example: Drip irrigation for tomatoes",
        width=390,
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
        text_size=14,
    )

    # -------------------------------------------------
    # Description
    # -------------------------------------------------

    description_field = ft.TextField(
        label="Tell us more",
        hint_text=(
            "Describe your question, farming method, "
            "problem, or experience..."
        ),
        width=390,
        min_lines=6,
        max_lines=10,
        multiline=True,
        border_radius=14,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
        text_size=14,
    )

    # -------------------------------------------------
    # Add Photo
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
                    size=27,
                ),

                ft.Column(
                    [
                        ft.Text(
                            "Add photos",
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color="#31572C",
                        ),

                        ft.Text(
                            "Optional — add your crop or field photo",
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
    # Post Button
    # -------------------------------------------------

    def publish_post(e):

        crop_dropdown.error_text = None
        title_field.error_text = None
        description_field.error_text = None

        valid = True

        if not crop_dropdown.value:
            crop_dropdown.error_text = "Select a crop"
            valid = False

        if not title_field.value or not title_field.value.strip():
            title_field.error_text = "Enter a post title"
            valid = False

        if (
            not description_field.value
            or not description_field.value.strip()
        ):
            description_field.error_text = "Write something about your post"
            valid = False

        if not valid:
            page.update()
            return

        page.snack_bar = ft.SnackBar(
            content=ft.Text(
                "🌱 Your post has been shared with the community!"
            )
        )

        page.snack_bar.open = True

        page.update()

    publish_button = ft.Container(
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
                    "Publish Post",
                    size=17,
                    weight=ft.FontWeight.BOLD,
                    color="#FFFFFF",
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=8,
        ),
        on_click=publish_post,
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

            post_type_section,

            ft.Container(height=12),

            crop_dropdown,

            ft.Container(height=12),

            location_field,

            ft.Container(height=12),

            title_field,

            ft.Container(height=12),

            description_field,

            ft.Container(height=14),

            photo_box,

            ft.Container(height=20),

            publish_button,

            ft.Container(height=25),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    return body