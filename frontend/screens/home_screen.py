import flet as ft


def home_screen(page: ft.Page, navigate):

    page.bgcolor = "#F7F9F2"
    page.padding = 0

    # -------------------------------------------------
    # Navigation helper
    # -------------------------------------------------

    def open_screen(screen_name):
        navigate(screen_name)

    # -------------------------------------------------
    # Header
    # -------------------------------------------------

    header = ft.Container(
        height=70,
        padding=ft.Padding.symmetric(horizontal=18),
        bgcolor="#FFFFFF",
        content=ft.Row(
            [
                ft.Column(
                    [
                        ft.Text(
                            "Good morning 👋",
                            size=12,
                            color="#7A8275",
                        ),
                        ft.Text(
                            "Ritul's Farm",
                            size=21,
                            weight=ft.FontWeight.BOLD,
                            color="#263522",
                        ),
                    ],
                    spacing=2,
                    expand=True,
                ),

                ft.Container(
                    content=ft.Text(
                        "R",
                        size=16,
                        weight=ft.FontWeight.BOLD,
                        color="#FFFFFF",
                    ),
                    width=42,
                    height=42,
                    alignment=ft.Alignment(0, 0),
                    bgcolor="#4F772D",
                    border_radius=21,
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Farm summary
    # -------------------------------------------------

    farm_summary = ft.Container(
        width=390,
        padding=18,
        bgcolor="#EAF2E3",
        border_radius=18,
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Column(
                            [
                                ft.Text(
                                    "MY FARM",
                                    size=10,
                                    weight=ft.FontWeight.BOLD,
                                    color="#6B755F",
                                ),
                                ft.Text(
                                    "Nashik, Maharashtra",
                                    size=16,
                                    weight=ft.FontWeight.BOLD,
                                    color="#31572C",
                                ),
                            ],
                            spacing=3,
                            expand=True,
                        ),

                        ft.Icon(
                            ft.Icons.LOCATION_ON_OUTLINED,
                            color="#4F772D",
                            size=25,
                        ),
                    ]
                ),

                ft.Container(height=15),

                ft.Row(
                    [
                        ft.Column(
                            [
                                ft.Text(
                                    "3",
                                    size=20,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                                ft.Text(
                                    "Acres",
                                    size=11,
                                    color="#6B755F",
                                ),
                            ],
                            spacing=2,
                        ),

                        ft.Container(expand=True),

                        ft.Column(
                            [
                                ft.Text(
                                    "2",
                                    size=20,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                                ft.Text(
                                    "Crops",
                                    size=11,
                                    color="#6B755F",
                                ),
                            ],
                            spacing=2,
                        ),

                        ft.Container(expand=True),

                        ft.Column(
                            [
                                ft.Text(
                                    "Kharif",
                                    size=16,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                                ft.Text(
                                    "2026",
                                    size=11,
                                    color="#6B755F",
                                ),
                            ],
                            spacing=2,
                        ),
                    ]
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Advisor banner
    # -------------------------------------------------

    advisor_banner = ft.Container(
        width=390,
        padding=16,
        bgcolor="#FFFFFF",
        border_radius=16,
        border=ft.Border.all(1, "#E1E6DC"),
        on_click=lambda e: navigate("advisor"),
        content=ft.Row(
            [
                ft.Container(
                    content=ft.Text(
                        "🌦️",
                        size=27,
                    ),
                    width=45,
                    height=45,
                    alignment=ft.Alignment(0, 0),
                    bgcolor="#E8F0F2",
                    border_radius=14,
                ),

                ft.Column(
                    [
                        ft.Text(
                            "Your crop advisor has an update",
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color="#263522",
                        ),
                        ft.Text(
                            "Soybean looks like a strong match this season.",
                            size=11,
                            color="#7A8275",
                        ),
                    ],
                    spacing=3,
                    expand=True,
                ),

                ft.Icon(
                    ft.Icons.CHEVRON_RIGHT,
                    color="#7A8275",
                ),
            ],
            spacing=10,
        ),
    )

    # -------------------------------------------------
    # Quick actions
    # -------------------------------------------------

    def quick_action(icon, title, subtitle, screen):

        return ft.Container(
            width=188,
            height=105,
            padding=14,
            bgcolor="#FFFFFF",
            border_radius=15,
            border=ft.Border.all(1, "#E1E6DC"),
            on_click=lambda e: open_screen(screen),
            content=ft.Column(
                [
                    ft.Icon(
                        icon,
                        size=26,
                        color="#4F772D",
                    ),
                    ft.Text(
                        title,
                        size=14,
                        weight=ft.FontWeight.BOLD,
                        color="#263522",
                    ),
                    ft.Text(
                        subtitle,
                        size=10,
                        color="#7A8275",
                    ),
                ],
                spacing=4,
            ),
        )

    quick_actions = ft.Row(
        [
            quick_action(
                ft.Icons.FORUM_OUTLINED,
                "Community",
                "Ask farmers",
                "chat",
            ),

            quick_action(
                ft.Icons.STORE_OUTLINED,
                "Farm Market",
                "Buy & sell crops",
                "market",
            ),
        ],
        spacing=12,
    )

    # -------------------------------------------------
    # Recent community post
    # -------------------------------------------------

    community_post = ft.Container(
        width=390,
        padding=16,
        bgcolor="#FFFFFF",
        border_radius=16,
        border=ft.Border.all(1, "#E1E6DC"),
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Container(
                            content=ft.Text(
                                "S",
                                size=13,
                                weight=ft.FontWeight.BOLD,
                                color="#FFFFFF",
                            ),
                            width=35,
                            height=35,
                            alignment=ft.Alignment(0, 0),
                            bgcolor="#6B8E4E",
                            border_radius=18,
                        ),

                        ft.Column(
                            [
                                ft.Text(
                                    "Suresh Kumar",
                                    size=13,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                                ft.Text(
                                    "Pune • 2 hours ago",
                                    size=10,
                                    color="#7A8275",
                                ),
                            ],
                            spacing=2,
                            expand=True,
                        ),

                        ft.Text(
                            "🌱",
                            size=18,
                        ),
                    ]
                ),

                ft.Container(height=10),

                ft.Text(
                    "Has anyone tried drip irrigation for tomatoes "
                    "on black soil? Looking for some advice.",
                    size=14,
                    color="#374131",
                ),

                ft.Container(height=10),

                ft.Row(
                    [
                        ft.Text(
                            "💬 12 replies",
                            size=11,
                            color="#6B755F",
                        ),

                        ft.Container(expand=True),

                        ft.Text(
                            "Join discussion →",
                            size=11,
                            weight=ft.FontWeight.BOLD,
                            color="#4F772D",
                        ),
                    ]
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Today's insight
    # -------------------------------------------------

    insight = ft.Container(
        width=390,
        padding=16,
        bgcolor="#F0F4EC",
        border_radius=15,
        content=ft.Row(
            [
                ft.Text(
                    "💡",
                    size=25,
                ),

                ft.Column(
                    [
                        ft.Text(
                            "Today's FarmFriend insight",
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color="#31572C",
                        ),
                        ft.Text(
                            "Farmers near you are discussing "
                            "water-saving methods.",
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
    # Bottom navigation
    # -------------------------------------------------

    home_nav = ft.GestureDetector(
        content=ft.Column(
            [
                ft.Icon(
                    ft.Icons.HOME,
                    color="#4F772D",
                    size=22,
                ),
                ft.Text(
                    "Home",
                    size=10,
                    color="#4F772D",
                ),
            ],
            spacing=2,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        on_tap=lambda e: navigate("home"),
    )

    community_nav = ft.GestureDetector(
        content=ft.Column(
            [
                ft.Icon(
                    ft.Icons.FORUM_OUTLINED,
                    color="#7A8275",
                    size=22,
                ),
                ft.Text(
                    "Community",
                    size=10,
                    color="#7A8275",
                ),
            ],
            spacing=2,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        on_tap=lambda e: navigate("chat"),
    )

    advisor_nav = ft.GestureDetector(
        content=ft.Column(
            [
                ft.Icon(
                    ft.Icons.AUTO_AWESOME,
                    color="#7A8275",
                    size=22,
                ),
                ft.Text(
                    "Advisor",
                    size=10,
                    color="#7A8275",
                ),
            ],
            spacing=2,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        on_tap=lambda e: navigate("advisor"),
    )

    market_nav = ft.GestureDetector(
        content=ft.Column(
            [
                ft.Icon(
                    ft.Icons.STORE_OUTLINED,
                    color="#7A8275",
                    size=22,
                ),
                ft.Text(
                    "Market",
                    size=10,
                    color="#7A8275",
                ),
            ],
            spacing=2,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        on_tap=lambda e: navigate("market"),
    )

    bottom_nav = ft.Container(
        height=70,
        bgcolor="#FFFFFF",
        border=ft.Border.only(
            top=ft.BorderSide(1, "#E1E6DC"),
        ),
        content=ft.Row(
            [
                home_nav,
                community_nav,
                advisor_nav,
                market_nav,
            ],
            alignment=ft.MainAxisAlignment.SPACE_AROUND,
        ),
    )

    # -------------------------------------------------
    # Main content
    # -------------------------------------------------

    content = ft.Column(
        [
            header,

            ft.Container(height=12),

            farm_summary,

            ft.Container(height=14),

            advisor_banner,

            ft.Container(height=18),

            ft.Text(
                "QUICK ACTIONS",
                size=11,
                weight=ft.FontWeight.BOLD,
                color="#7A8275",
                width=390,
            ),

            ft.Container(height=9),

            quick_actions,

            ft.Container(height=18),

            ft.Text(
                "FROM YOUR COMMUNITY",
                size=11,
                weight=ft.FontWeight.BOLD,
                color="#7A8275",
                width=390,
            ),

            ft.Container(height=9),

            community_post,

            ft.Container(height=14),

            insight,

            ft.Container(height=20),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    # -------------------------------------------------
    # Final page
    # -------------------------------------------------

    return ft.Column(
        [
            content,
            bottom_nav,
        ],
        spacing=0,
        expand=True,
    )