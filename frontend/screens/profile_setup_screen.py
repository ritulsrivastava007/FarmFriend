import flet as ft


def profile_setup_screen(page: ft.Page):

    page.bgcolor = "#F7F9F2"
    page.padding = 0

    # -----------------------------
    # Input fields
    # -----------------------------

    name_field = ft.TextField(
        label="Your name",
        hint_text="Enter your name",
        width=330,
        height=58,
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        text_size=16,
        bgcolor="#FFFFFF",
    )

    phone_field = ft.TextField(
        label="Mobile number",
        hint_text="Enter your mobile number",
        width=330,
        height=58,
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        text_size=16,
        keyboard_type=ft.KeyboardType.PHONE,
        bgcolor="#FFFFFF",
    )

    # -----------------------------
    # Continue button
    # -----------------------------

    def continue_clicked(e):
        if not name_field.value:
            name_field.error_text = "Please enter your name"
            page.update()
            return

        if not phone_field.value:
            phone_field.error_text = "Please enter your mobile number"
            page.update()
            return

        # Temporary behavior.
        # Navigation will be connected when we build the app router.
        print("Profile created:", name_field.value)

    continue_button = ft.Container(
        content=ft.Text(
            "Continue  →",
            size=18,
            weight=ft.FontWeight.BOLD,
            color="#FFFFFF",
        ),
        width=330,
        height=58,
        alignment=ft.Alignment(0, 0),
        bgcolor="#4F772D",
        border_radius=14,
        on_click=continue_clicked,
    )

    # -----------------------------
    # Main content
    # -----------------------------

    content = ft.Column(
        [
            ft.Container(height=35),

            # Back button
            ft.Row(
                [
                    ft.IconButton(
                        icon=ft.Icons.ARROW_BACK,
                        icon_color="#31572C",
                        icon_size=25,
                        on_click=lambda e: print("Go back"),
                    )
                ],
                width=330,
            ),

            ft.Container(height=15),

            # Icon
            ft.Container(
                content=ft.Text(
                    "👨‍🌾",
                    size=55,
                ),
                alignment=ft.Alignment(0, 0),
            ),

            ft.Container(height=8),

            ft.Text(
                "Let's get to know you",
                size=27,
                weight=ft.FontWeight.BOLD,
                color="#31572C",
                text_align=ft.TextAlign.CENTER,
            ),

            ft.Container(height=8),

            ft.Text(
                "Create your FarmFriend profile",
                size=16,
                color="#5C6657",
                text_align=ft.TextAlign.CENTER,
            ),

            ft.Container(height=30),

            name_field,

            ft.Container(height=12),

            phone_field,

            ft.Container(height=25),

            continue_button,

            ft.Container(height=15),

            ft.Text(
                "Your information stays private.",
                size=13,
                color="#7A8275",
                text_align=ft.TextAlign.CENTER,
            ),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
    )

    return ft.Container(
        content=content,
        expand=True,
        alignment=ft.Alignment(0, 0),
        padding=ft.Padding.symmetric(horizontal=20),
    )