import flet as ft


def language_screen(page: ft.Page, navigate):

    page.bgcolor = "#F7F9F2"
    page.padding = 0

    # -------------------------------------------------
    # Current Language
    # -------------------------------------------------

    selected_language = {
        "value": "English"
    }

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
                    on_click=lambda e: navigate("profile"),
                ),

                ft.Text(
                    "Language",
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
        padding=17,
        bgcolor="#EAF2E3",
        border_radius=16,
        content=ft.Row(
            [
                ft.Text(
                    "🌐",
                    size=29,
                ),

                ft.Column(
                    [
                        ft.Text(
                            "FarmFriend speaks your language",
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color="#31572C",
                        ),

                        ft.Text(
                            "Choose the language you are most comfortable with.",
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
    # Selected Language Text
    # -------------------------------------------------

    selected_text = ft.Text(
        "Selected language: English",
        size=12,
        color="#4F772D",
        weight=ft.FontWeight.BOLD,
    )

    # -------------------------------------------------
    # Language List
    # -------------------------------------------------

    languages = [
        ("English", "English", "🇬🇧"),
        ("हिन्दी", "Hindi", "🇮🇳"),
        ("मराठी", "Marathi", "🇮🇳"),
        ("தமிழ்", "Tamil", "🇮🇳"),
        ("తెలుగు", "Telugu", "🇮🇳"),
        ("বাংলা", "Bengali", "🇮🇳"),
        ("ગુજરાતી", "Gujarati", "🇮🇳"),
        ("ಕನ್ನಡ", "Kannada", "🇮🇳"),
        ("ਪੰਜਾਬੀ", "Punjabi", "🇮🇳"),
        ("മലയാളം", "Malayalam", "🇮🇳"),
    ]

    language_buttons = []

    def choose_language(language_name):

        selected_language["value"] = language_name

        selected_text.value = (
            f"Selected language: {language_name}"
        )

        for item in language_buttons:

            button_language = item["language"]
            container = item["container"]
            check = item["check"]

            if button_language == language_name:
                container.bgcolor = "#EAF2E3"
                container.border = ft.Border.all(
                    1,
                    "#4F772D",
                )
                check.visible = True

            else:
                container.bgcolor = "#FFFFFF"
                container.border = ft.Border.all(
                    1,
                    "#E1E6DC",
                )
                check.visible = False

        page.update()

    for display_name, english_name, flag in languages:

        check_icon = ft.Icon(
            ft.Icons.CHECK_CIRCLE,
            color="#4F772D",
            size=21,
            visible=english_name == "English",
        )

        language_container = ft.Container(
            width=390,
            height=58,
            padding=ft.Padding.symmetric(
                horizontal=15,
            ),
            bgcolor=(
                "#EAF2E3"
                if english_name == "English"
                else "#FFFFFF"
            ),
            border=ft.Border.all(
                1,
                (
                    "#4F772D"
                    if english_name == "English"
                    else "#E1E6DC"
                ),
            ),
            border_radius=14,
        )

        language_container.content = ft.Row(
            [
                ft.Text(
                    flag,
                    size=20,
                ),

                ft.Column(
                    [
                        ft.Text(
                            display_name,
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color="#263522",
                        ),

                        ft.Text(
                            english_name,
                            size=9,
                            color="#7A8275",
                        ),
                    ],
                    spacing=1,
                    expand=True,
                ),

                check_icon,
            ],
            spacing=10,
        )

        language_container.on_click = (
            lambda e, name=english_name:
            choose_language(name)
        )

        language_buttons.append(
            {
                "language": english_name,
                "container": language_container,
                "check": check_icon,
            }
        )

    # -------------------------------------------------
    # Translation Explanation
    # -------------------------------------------------

    translation_info = ft.Container(
        width=390,
        padding=16,
        bgcolor="#FFFFFF",
        border_radius=15,
        border=ft.Border.all(1, "#E1E6DC"),
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Icon(
                            ft.Icons.TRANSLATE,
                            color="#4F772D",
                            size=22,
                        ),

                        ft.Text(
                            "Automatic translation",
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color="#31572C",
                        ),
                    ],
                    spacing=8,
                ),

                ft.Container(height=8),

                ft.Text(
                    "FarmFriend will translate community messages "
                    "into the language selected by the receiver.",
                    size=10,
                    color="#5C6657",
                ),

                ft.Container(height=10),

                ft.Container(
                    padding=10,
                    bgcolor="#F0F4EC",
                    border_radius=11,
                    content=ft.Column(
                        [
                            ft.Text(
                                "Example",
                                size=9,
                                weight=ft.FontWeight.BOLD,
                                color="#7A8275",
                            ),

                            ft.Text(
                                "Marathi farmer → Marathi message",
                                size=10,
                                color="#263522",
                            ),

                            ft.Text(
                                "Tamil farmer → Tamil translation",
                                size=10,
                                color="#263522",
                            ),
                        ],
                        spacing=3,
                    ),
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Save Button
    # -------------------------------------------------

    def save_language(e):

        page.snack_bar = ft.SnackBar(
            content=ft.Text(
                f"🌐 Language set to "
                f"{selected_language['value']}"
            )
        )

        page.snack_bar.open = True

        page.update()

    save_button = ft.Container(
        width=390,
        height=55,
        bgcolor="#4F772D",
        border_radius=14,
        alignment=ft.Alignment(0, 0),
        content=ft.Row(
            [
                ft.Icon(
                    ft.Icons.CHECK,
                    color="#FFFFFF",
                    size=21,
                ),

                ft.Text(
                    "Save Language",
                    size=16,
                    weight=ft.FontWeight.BOLD,
                    color="#FFFFFF",
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=8,
        ),
        on_click=save_language,
    )

    # -------------------------------------------------
    # Main Content
    # -------------------------------------------------

    body = ft.Column(
        [
            header,

            ft.Container(height=12),

            intro,

            ft.Container(height=15),

            selected_text,

            ft.Container(height=10),

            *[
                item["container"]
                for item in language_buttons
            ],

            ft.Container(height=18),

            translation_info,

            ft.Container(height=18),

            save_button,

            ft.Container(height=25),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    return body