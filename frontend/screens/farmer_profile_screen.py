import flet as ft


def farmer_profile_screen(page: ft.Page, navigate):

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
                    "Farmer Profile",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color="#263522",
                ),

                ft.Container(expand=True),

                ft.Icon(
                    ft.Icons.MORE_HORIZ,
                    color="#31572C",
                    size=25,
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Profile Header
    # -------------------------------------------------

    profile_header = ft.Container(
        width=390,
        padding=20,
        bgcolor="#FFFFFF",
        border_radius=18,
        border=ft.Border.all(1, "#E1E6DC"),
        content=ft.Column(
            [
                ft.Container(
                    content=ft.Text(
                        "S",
                        size=28,
                        weight=ft.FontWeight.BOLD,
                        color="#FFFFFF",
                    ),
                    width=78,
                    height=78,
                    alignment=ft.Alignment(0, 0),
                    bgcolor="#6B8E4E",
                    border_radius=39,
                ),

                ft.Container(height=10),

                ft.Text(
                    "Suresh Kumar",
                    size=21,
                    weight=ft.FontWeight.BOLD,
                    color="#263522",
                ),

                ft.Text(
                    "🌱 Farmer • Tomato & Onion",
                    size=12,
                    color="#5C6657",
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
                            "Pune, Maharashtra",
                            size=11,
                            color="#7A8275",
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=4,
                ),

                ft.Container(height=15),

                ft.Row(
                    [
                        ft.Column(
                            [
                                ft.Text(
                                    "2.4k",
                                    size=17,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                                ft.Text(
                                    "Helpful votes",
                                    size=10,
                                    color="#7A8275",
                                ),
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=2,
                        ),

                        ft.Container(
                            width=1,
                            height=35,
                            bgcolor="#E1E6DC",
                        ),

                        ft.Column(
                            [
                                ft.Text(
                                    "38",
                                    size=17,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                                ft.Text(
                                    "Posts",
                                    size=10,
                                    color="#7A8275",
                                ),
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=2,
                        ),

                        ft.Container(
                            width=1,
                            height=35,
                            bgcolor="#E1E6DC",
                        ),

                        ft.Column(
                            [
                                ft.Text(
                                    "6",
                                    size=17,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                                ft.Text(
                                    "Methods shared",
                                    size=10,
                                    color="#7A8275",
                                ),
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=2,
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_AROUND,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=0,
        ),
    )

    # -------------------------------------------------
    # Follow / Message
    # -------------------------------------------------

    follow_button = ft.Container(
        expand=True,
        height=48,
        bgcolor="#4F772D",
        border_radius=13,
        alignment=ft.Alignment(0, 0),
        content=ft.Text(
            "Follow Farmer",
            size=14,
            weight=ft.FontWeight.BOLD,
            color="#FFFFFF",
        ),
    )

    message_button = ft.Container(
        expand=True,
        height=48,
        bgcolor="#FFFFFF",
        border_radius=13,
        border=ft.Border.all(1, "#4F772D"),
        alignment=ft.Alignment(0, 0),
        content=ft.Row(
            [
                ft.Icon(
                    ft.Icons.MESSAGE_OUTLINED,
                    size=18,
                    color="#4F772D",
                ),
                ft.Text(
                    "Message",
                    size=14,
                    weight=ft.FontWeight.BOLD,
                    color="#4F772D",
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=6,
        ),
        on_click=lambda e: navigate("chat"),
    )

    action_buttons = ft.Row(
        [
            follow_button,
            message_button,
        ],
        width=390,
        spacing=10,
    )

    # -------------------------------------------------
    # Farming Information
    # -------------------------------------------------

    farming_info = ft.Container(
        width=390,
        padding=16,
        bgcolor="#FFFFFF",
        border_radius=16,
        border=ft.Border.all(1, "#E1E6DC"),
        content=ft.Column(
            [
                ft.Text(
                    "FARMING INFORMATION",
                    size=10,
                    weight=ft.FontWeight.BOLD,
                    color="#7A8275",
                ),

                ft.Container(height=8),

                ft.Row(
                    [
                        ft.Text(
                            "🌾",
                            size=22,
                        ),

                        ft.Column(
                            [
                                ft.Text(
                                    "Main crops",
                                    size=11,
                                    color="#7A8275",
                                ),
                                ft.Text(
                                    "Tomato • Onion • Wheat",
                                    size=13,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                            ],
                            spacing=2,
                            expand=True,
                        ),
                    ],
                    spacing=10,
                ),

                ft.Container(height=12),

                ft.Row(
                    [
                        ft.Text(
                            "📐",
                            size=22,
                        ),

                        ft.Column(
                            [
                                ft.Text(
                                    "Farm size",
                                    size=11,
                                    color="#7A8275",
                                ),
                                ft.Text(
                                    "6.5 acres",
                                    size=13,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
                                ),
                            ],
                            spacing=2,
                            expand=True,
                        ),
                    ],
                    spacing=10,
                ),

                ft.Container(height=12),

                ft.Row(
                    [
                        ft.Text(
                            "💧",
                            size=22,
                        ),

                        ft.Column(
                            [
                                ft.Text(
                                    "Irrigation",
                                    size=11,
                                    color="#7A8275",
                                ),
                                ft.Text(
                                    "Drip + Borewell",
                                    size=13,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263522",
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
    # Trust Badge
    # -------------------------------------------------

    trust_banner = ft.Container(
        width=390,
        padding=15,
        bgcolor="#EAF2E3",
        border_radius=15,
        content=ft.Row(
            [
                ft.Container(
                    content=ft.Icon(
                        ft.Icons.VERIFIED_OUTLINED,
                        color="#4F772D",
                        size=24,
                    ),
                    width=42,
                    height=42,
                    alignment=ft.Alignment(0, 0),
                    bgcolor="#FFFFFF",
                    border_radius=21,
                ),

                ft.Column(
                    [
                        ft.Text(
                            "Trusted community farmer",
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color="#31572C",
                        ),

                        ft.Text(
                            "Other farmers have found 94% of his "
                            "shared methods useful.",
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
    # Recent Posts
    # -------------------------------------------------

    recent_posts = [
        {
            "crop": "🍅 Tomato",
            "title": "Drip irrigation on black soil",
            "time": "2 hours ago",
            "replies": "12 replies",
        },
        {
            "crop": "🧅 Onion",
            "title": "Low-cost onion storage method",
            "time": "4 days ago",
            "replies": "8 replies",
        },
        {
            "crop": "🌱 General",
            "title": "Sharing my water-saving techniques",
            "time": "1 week ago",
            "replies": "21 replies",
        },
    ]

    def recent_post_card(post):

        return ft.Container(
            width=390,
            padding=14,
            bgcolor="#FFFFFF",
            border_radius=14,
            border=ft.Border.all(1, "#E1E6DC"),
            on_click=lambda e: navigate("post_details"),
            content=ft.Row(
                [
                    ft.Column(
                        [
                            ft.Text(
                                post["crop"],
                                size=10,
                                color="#4F772D",
                                weight=ft.FontWeight.BOLD,
                            ),

                            ft.Text(
                                post["title"],
                                size=13,
                                weight=ft.FontWeight.BOLD,
                                color="#263522",
                            ),

                            ft.Text(
                                f'{post["time"]} • {post["replies"]}',
                                size=10,
                                color="#7A8275",
                            ),
                        ],
                        spacing=4,
                        expand=True,
                    ),

                    ft.Icon(
                        ft.Icons.CHEVRON_RIGHT,
                        color="#8A9184",
                        size=20,
                    ),
                ],
                spacing=8,
            ),
        )

    # -------------------------------------------------
    # Main Content
    # -------------------------------------------------

    body = ft.Column(
        [
            header,

            ft.Container(height=12),

            profile_header,

            ft.Container(height=12),

            action_buttons,

            ft.Container(height=16),

            farming_info,

            ft.Container(height=12),

            trust_banner,

            ft.Container(height=20),

            ft.Row(
                [
                    ft.Text(
                        "RECENT POSTS",
                        size=11,
                        weight=ft.FontWeight.BOLD,
                        color="#7A8275",
                    ),

                    ft.Container(expand=True),

                    ft.Text(
                        "See all",
                        size=11,
                        color="#4F772D",
                        weight=ft.FontWeight.BOLD,
                    ),
                ],
                width=390,
            ),

            ft.Container(height=10),

            *[
                recent_post_card(post)
                for post in recent_posts
            ],

            ft.Container(height=25),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    return body