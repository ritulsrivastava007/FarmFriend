import flet as ft


def welcome_screen(page: ft.Page):

    page.bgcolor = "#F7F9F2"
    page.padding = 0

    def select_language(e):
        selected = e.control.data

        for button in language_buttons:
            if button.data == selected:
                button.bgcolor = "#DDECCB"
                button.color = "#31572C"
            else:
                button.bgcolor = "#FFFFFF"
                button.color = "#333333"

        page.update()

    # Language buttons
    language_buttons = []

    languages = [
        ("🇮🇳  हिंदी", "hindi"),
        ("🇬🇧  English", "english"),
        ("🇮🇳  मराठी", "marathi"),
        ("🇮🇳  தமிழ்", "tamil"),
    ]

    for name, code in languages:

        button = ft.Container(
            content=ft.Text(
                name,
                size=18,
                weight=ft.FontWeight.W_500,
            ),
            width=330,
            height=58,
            alignment=ft.Alignment(0, 0),
            bgcolor="#FFFFFF",
            border_radius=12,
            border=ft.Border.all(1, "#D8DED2"),
            data=code,
            on_click=select_language,
        )

        language_buttons.append(button)

    content = ft.Column(
        [
            ft.Container(height=35),

            # Logo
            ft.Container(
                content=ft.Text(
                    "🌾",
                    size=58,
                ),
                alignment=ft.Alignment(0, 0),
            ),

            ft.Text(
                "FarmFriend",
                size=32,
                weight=ft.FontWeight.BOLD,
                color="#31572C",
                text_align=ft.TextAlign.CENTER,
            ),

            ft.Container(height=8),

            ft.Text(
                "Where farmers learn,\n"
                "share & grow together",
                size=17,
                color="#5C6657",
                text_align=ft.TextAlign.CENTER,
            ),

            ft.Container(height=35),

            ft.Text(
                "Choose your language",
                size=21,
                weight=ft.FontWeight.BOLD,
                color="#263522",
                text_align=ft.TextAlign.CENTER,
            ),

            ft.Container(height=18),

            *language_buttons,

            ft.Container(height=20),

            ft.Container(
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
            ),

            ft.Container(height=15),

            ft.Text(
                "You can change this later",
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