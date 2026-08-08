import flet as ft


def profile_screen(page: ft.Page, navigate):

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
                    on_click=lambda e: navigate("home"),
                ),

                ft.Text(
                    "My Profile",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color="#263522",
                ),

                ft.Container(expand=True),

                ft.Icon(
                    ft.Icons.EDIT_OUTLINED,
                    color="#31572C",
                    size=23,
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Profile Card
    # -------------------------------------------------

    profile_card = ft.Container(
        width=390,
        padding=20,
        bgcolor="#FFFFFF",
        border_radius=18,
        border=ft.Border.all(1, "#E1E6DC"),
        content=ft.Column(
            [
                ft.Container(
                    content=ft.Text(
                        "R",
                        size=28,
                        weight=ft.FontWeight.BOLD,
                        color="#FFFFFF",
                    ),
                    width=78,
                    height=78,
                    alignment=ft.Alignment(0, 0),
                    bgcolor="#4F772D",
                    border_radius=39,
                ),

                ft.Container(height=10),

                ft.Text(
                    "Ritul Srivastava",
                    size=21,
                    weight=ft.FontWeight.BOLD,
                    color="#263522",
                ),

                ft.Text(
                    "Farmer • FarmFriend member",
                    size=11,
                    color="#7A8275",
                ),

                ft.Container(height=4),

                ft.Row(
                    [
                        ft.Icon(
                            ft.Icons.LOCATION_ON_OUTLINED,
                            size=16,
                            color="#4F772D",
                        ),

                        ft.Text(
                            "Nashik, Maharashtra",
                            size=11,
                            color="#5C6657",
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=4,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=0,
        ),
    )

    # -------------------------------------------------
    # Farm Details
    # -------------------------------------------------

    farm_details = ft.Container(
        width=390,
        padding=16,
        bgcolor="#FFFFFF",
        border_radius=16,
        border=ft.Border.all(1, "#E1E6DC"),
        content=ft.Column(
            [
                ft.Text(
                    "MY FARM",
                    size=10,
                    weight=ft.FontWeight.BOLD,
                    color="#7A8275",
                ),

                ft.Container(height=10),

                ft.Row(
                    [
                        ft.Text(
                            "📐",
                            size=21,
                        ),

                        ft.Column(
                            [
                                ft.Text(
                                    "Farm size",
                                    size=10,
                                    color="#7A8275",
                                ),
                                ft.Text(
                                    "3 acres",
                                    size=13,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                            ],
                            spacing=2,
                            expand=True,
                        ),

                        ft.Icon(
                            ft.Icons.CHEVRON_RIGHT,
                            color="#8A9184",
                            size=20,
                        ),
                    ],
                    spacing=10,
                ),

                ft.Container(height=12),

                ft.Row(
                    [
                        ft.Text(
                            "🌱",
                            size=21,
                        ),

                        ft.Column(
                            [
                                ft.Text(
                                    "Main crops",
                                    size=10,
                                    color="#7A8275",
                                ),
                                ft.Text(
                                    "Tomato • Onion",
                                    size=13,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                            ],
                            spacing=2,
                            expand=True,
                        ),

                        ft.Icon(
                            ft.Icons.CHEVRON_RIGHT,
                            color="#8A9184",
                            size=20,
                        ),
                    ],
                    spacing=10,
                ),

                ft.Container(height=12),

                ft.Row(
                    [
                        ft.Text(
                            "📍",
                            size=21,
                        ),

                        ft.Column(
                            [
                                ft.Text(
                                    "Farm location",
                                    size=10,
                                    color="#7A8275",
                                ),
                                ft.Text(
                                    "Nashik, Maharashtra",
                                    size=13,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                            ],
                            spacing=2,
                            expand=True,
                        ),

                        ft.Icon(
                            ft.Icons.CHEVRON_RIGHT,
                            color="#8A9184",
                            size=20,
                        ),
                    ],
                    spacing=10,
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Language
    # -------------------------------------------------

    language_card = ft.Container(
        width=390,
        height=60,
        padding=14,
        bgcolor="#FFFFFF",
        border_radius=15,
        border=ft.Border.all(1, "#E1E6DC"),
        on_click=lambda e: navigate("language"),
        content=ft.Row(
            [
                ft.Container(
                    content=ft.Text(
                        "🌐",
                        size=21,
                    ),
                    width=38,
                    height=38,
                    alignment=ft.Alignment(0, 0),
                    bgcolor="#EAF2E3",
                    border_radius=12,
                ),

                ft.Column(
                    [
                        ft.Text(
                            "Language",
                            size=12,
                            weight=ft.FontWeight.BOLD,
                            color="#263522",
                        ),
                        ft.Text(
                            "English",
                            size=10,
                            color="#7A8275",
                        ),
                    ],
                    spacing=2,
                    expand=True,
                ),

                ft.Icon(
                    ft.Icons.CHEVRON_RIGHT,
                    color="#8A9184",
                    size=20,
                ),
            ],
            spacing=10,
        ),
    )

    # -------------------------------------------------
    # My Posts
    # -------------------------------------------------

    posts_card = ft.Container(
        width=390,
        height=60,
        padding=14,
        bgcolor="#FFFFFF",
        border_radius=15,
        border=ft.Border.all(1, "#E1E6DC"),
        on_click=lambda e: navigate("chat"),
        content=ft.Row(
            [
                ft.Container(
                    content=ft.Icon(
                        ft.Icons.FORUM_OUTLINED,
                        color="#4F772D",
                        size=21,
                    ),
                    width=38,
                    height=38,
                    alignment=ft.Alignment(0, 0),
                    bgcolor="#EAF2E3",
                    border_radius=12,
                ),

                ft.Column(
                    [
                        ft.Text(
                            "My Community Posts",
                            size=12,
                            weight=ft.FontWeight.BOLD,
                            color="#263522",
                        ),
                        ft.Text(
                            "View your discussions and experiences",
                            size=10,
                            color="#7A8275",
                        ),
                    ],
                    spacing=2,
                    expand=True,
                ),

                ft.Icon(
                    ft.Icons.CHEVRON_RIGHT,
                    color="#8A9184",
                    size=20,
                ),
            ],
            spacing=10,
        ),
    )

    # -------------------------------------------------
    # My Listings
    # -------------------------------------------------

    listings_card = ft.Container(
        width=390,
        height=60,
        padding=14,
        bgcolor="#FFFFFF",
        border_radius=15,
        border=ft.Border.all(1, "#E1E6DC"),
        on_click=lambda e: navigate("market"),
        content=ft.Row(
            [
                ft.Container(
                    content=ft.Icon(
                        ft.Icons.STORE_OUTLINED,
                        color="#4F772D",
                        size=21,
                    ),
                    width=38,
                    height=38,
                    alignment=ft.Alignment(0, 0),
                    bgcolor="#EAF2E3",
                    border_radius=12,
                ),

                ft.Column(
                    [
                        ft.Text(
                            "My Crop Listings",
                            size=12,
                            weight=ft.FontWeight.BOLD,
                            color="#263522",
                        ),
                        ft.Text(
                            "Manage crops you've listed for sale",
                            size=10,
                            color="#7A8275",
                        ),
                    ],
                    spacing=2,
                    expand=True,
                ),

                ft.Icon(
                    ft.Icons.CHEVRON_RIGHT,
                    color="#8A9184",
                    size=20,
                ),
            ],
            spacing=10,
        ),
    )

    # -------------------------------------------------
    # Main Content
    # -------------------------------------------------

    body = ft.Column(
        [
            header,

            ft.Container(height=12),

            profile_card,

            ft.Container(height=15),

            farm_details,

            ft.Container(height=18),

            ft.Text(
                "SETTINGS",
                size=10,
                weight=ft.FontWeight.BOLD,
                color="#7A8275",
                width=390,
            ),

            ft.Container(height=9),

            language_card,

            ft.Container(height=9),

            posts_card,

            ft.Container(height=9),

            listings_card,

            ft.Container(height=25),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    return body