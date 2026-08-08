import flet as ft


def home_screen(page: ft.Page):

    page.bgcolor = "#F7F9F2"
    page.padding = 0

    # -------------------------------------------------
    # Sample farming posts
    # -------------------------------------------------

    posts = [
        {
            "name": "Ramesh Patil",
            "location": "Nashik, Maharashtra",
            "crop": "Onion",
            "title": "Low-cost onion farming method",
            "description": (
                "I tried this method on 2 acres this season. "
                "Water usage was lower and the crop quality was better."
            ),
            "result": "+18% yield",
            "tried": "127 farmers tried this",
            "emoji": "🧅",
        },
        {
            "name": "Suresh Kumar",
            "location": "Coimbatore, Tamil Nadu",
            "crop": "Tomato",
            "title": "Better tomato irrigation schedule",
            "description": (
                "Sharing the irrigation schedule that worked well "
                "during a low-water season."
            ),
            "result": "-15% water",
            "tried": "84 farmers tried this",
            "emoji": "🍅",
        },
        {
            "name": "Amit Singh",
            "location": "Ludhiana, Punjab",
            "crop": "Wheat",
            "title": "My wheat farming experiment",
            "description": (
                "Changed my sowing method this season and recorded "
                "the results from start to harvest."
            ),
            "result": "+12% yield",
            "tried": "63 farmers tried this",
            "emoji": "🌾",
        },
    ]

    # -------------------------------------------------
    # Post card
    # -------------------------------------------------

    def create_post(post):

        return ft.Container(
            width=390,
            padding=18,
            margin=ft.Margin.only(bottom=15),
            bgcolor="#FFFFFF",
            border_radius=18,
            border=ft.Border.all(1, "#E1E6DC"),
            shadow=ft.BoxShadow(
                blur_radius=8,
                spread_radius=0,
                offset=ft.Offset(0, 2),
                color="#18000000",
            ),
            content=ft.Column(
                [
                    # Farmer information
                    ft.Row(
                        [
                            ft.Container(
                                content=ft.Text(
                                    "👨‍🌾",
                                    size=24,
                                ),
                                width=46,
                                height=46,
                                alignment=ft.Alignment(0, 0),
                                bgcolor="#EEF4E8",
                                border_radius=23,
                            ),

                            ft.Column(
                                [
                                    ft.Text(
                                        post["name"],
                                        size=16,
                                        weight=ft.FontWeight.BOLD,
                                        color="#263522",
                                    ),
                                    ft.Text(
                                        post["location"],
                                        size=12,
                                        color="#7A8275",
                                    ),
                                ],
                                spacing=2,
                            ),

                            ft.Container(expand=True),

                            ft.Text(
                                post["emoji"],
                                size=28,
                            ),
                        ]
                    ),

                    ft.Container(height=15),

                    # Crop tag
                    ft.Container(
                        content=ft.Text(
                            f"🌱 {post['crop']}",
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color="#31572C",
                        ),
                        padding=ft.Padding.symmetric(
                            horizontal=12,
                            vertical=6,
                        ),
                        bgcolor="#EAF2E3",
                        border_radius=20,
                    ),

                    ft.Container(height=10),

                    # Title
                    ft.Text(
                        post["title"],
                        size=20,
                        weight=ft.FontWeight.BOLD,
                        color="#263522",
                    ),

                    ft.Container(height=7),

                    # Description
                    ft.Text(
                        post["description"],
                        size=14,
                        color="#5C6657",
                        max_lines=3,
                        overflow=ft.TextOverflow.ELLIPSIS,
                    ),

                    ft.Container(height=15),

                    # Result section
                    ft.Container(
                        padding=14,
                        bgcolor="#F4F7F0",
                        border_radius=12,
                        content=ft.Row(
                            [
                                ft.Column(
                                    [
                                        ft.Text(
                                            "RESULT",
                                            size=10,
                                            weight=ft.FontWeight.BOLD,
                                            color="#7A8275",
                                        ),
                                        ft.Text(
                                            post["result"],
                                            size=19,
                                            weight=ft.FontWeight.BOLD,
                                            color="#4F772D",
                                        ),
                                    ],
                                    spacing=2,
                                ),

                                ft.Container(expand=True),

                                ft.Column(
                                    [
                                        ft.Text(
                                            "COMMUNITY",
                                            size=10,
                                            weight=ft.FontWeight.BOLD,
                                            color="#7A8275",
                                        ),
                                        ft.Text(
                                            post["tried"],
                                            size=12,
                                            color="#4F5A48",
                                        ),
                                    ],
                                    spacing=2,
                                    horizontal_alignment=ft.CrossAxisAlignment.END,
                                ),
                            ]
                        ),
                    ),

                    ft.Container(height=14),

                    # Actions
                    ft.Row(
                        [
                            ft.TextButton(
                                content=ft.Row(
                                    [
                                        ft.Icon(
                                            ft.Icons.VOLUNTEER_ACTIVISM_OUTLINED,
                                            size=20,
                                        ),
                                        ft.Text("Try this"),
                                    ],
                                    spacing=5,
                                ),
                                style=ft.ButtonStyle(
                                    color="#4F772D",
                                ),
                            ),

                            ft.TextButton(
                                content=ft.Row(
                                    [
                                        ft.Icon(
                                            ft.Icons.FORUM_OUTLINED,
                                            size=20,
                                        ),
                                        ft.Text("Discuss"),
                                    ],
                                    spacing=5,
                                ),
                                style=ft.ButtonStyle(
                                    color="#5C6657",
                                ),
                            ),
                        ]
                    ),
                ]
            ),
        )

    # -------------------------------------------------
    # Header
    # -------------------------------------------------

    header = ft.Container(
        padding=ft.Padding.only(
            left=20,
            right=20,
            top=18,
            bottom=12,
        ),
        bgcolor="#F7F9F2",
        content=ft.Row(
            [
                ft.Column(
                    [
                        ft.Text(
                            "Good morning 👋",
                            size=14,
                            color="#7A8275",
                        ),
                        ft.Text(
                            "FarmFriend",
                            size=27,
                            weight=ft.FontWeight.BOLD,
                            color="#31572C",
                        ),
                    ],
                    spacing=2,
                ),

                ft.Container(expand=True),

                ft.Container(
                    content=ft.Icon(
                        ft.Icons.NOTIFICATIONS_OUTLINED,
                        color="#31572C",
                        size=25,
                    ),
                    width=45,
                    height=45,
                    alignment=ft.Alignment(0, 0),
                    bgcolor="#FFFFFF",
                    border_radius=14,
                    border=ft.Border.all(1, "#E1E6DC"),
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Search
    # -------------------------------------------------

    search = ft.Container(
        width=390,
        height=50,
        bgcolor="#FFFFFF",
        border_radius=14,
        border=ft.Border.all(1, "#E1E6DC"),
        padding=ft.Padding.symmetric(horizontal=15),
        content=ft.Row(
            [
                ft.Icon(
                    ft.Icons.SEARCH,
                    color="#7A8275",
                    size=22,
                ),
                ft.Text(
                    "Search farming methods...",
                    size=14,
                    color="#8A9184",
                ),
            ],
        ),
    )

    # -------------------------------------------------
    # Quick categories
    # -------------------------------------------------

    categories = ft.Row(
        [
            ft.Container(
                content=ft.Text(
                    "🌾 My crops",
                    size=13,
                    weight=ft.FontWeight.BOLD,
                    color="#31572C",
                ),
                padding=ft.Padding.symmetric(
                    horizontal=14,
                    vertical=9,
                ),
                bgcolor="#EAF2E3",
                border_radius=20,
            ),
            ft.Container(
                content=ft.Text(
                    "🔥 Trending",
                    size=13,
                    weight=ft.FontWeight.BOLD,
                    color="#6B5A2A",
                ),
                padding=ft.Padding.symmetric(
                    horizontal=14,
                    vertical=9,
                ),
                bgcolor="#F5F0DC",
                border_radius=20,
            ),
            ft.Container(
                content=ft.Text(
                    "📍 Nearby",
                    size=13,
                    weight=ft.FontWeight.BOLD,
                    color="#49616A",
                ),
                padding=ft.Padding.symmetric(
                    horizontal=14,
                    vertical=9,
                ),
                bgcolor="#E8F0F2",
                border_radius=20,
            ),
        ],
        spacing=8,
        scroll=ft.ScrollMode.AUTO,
    )

    # -------------------------------------------------
    # Bottom navigation
    # -------------------------------------------------

    bottom_navigation = ft.Container(
        bgcolor="#FFFFFF",
        border=ft.Border.only(
            top=ft.BorderSide(1, "#E1E6DC"),
        ),
        padding=ft.Padding.only(
            top=8,
            bottom=8,
        ),
        content=ft.Row(
            [
                ft.Column(
                    [
                        ft.Icon(
                            ft.Icons.HOME_ROUNDED,
                            color="#4F772D",
                            size=23,
                        ),
                        ft.Text(
                            "Home",
                            size=11,
                            color="#4F772D",
                            weight=ft.FontWeight.BOLD,
                        ),
                    ],
                    spacing=2,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),

                ft.Column(
                    [
                        ft.Icon(
                            ft.Icons.SPA_OUTLINED,
                            color="#7A8275",
                            size=23,
                        ),
                        ft.Text(
                            "Methods",
                            size=11,
                            color="#7A8275",
                        ),
                    ],
                    spacing=2,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),

                ft.Container(
                    content=ft.Icon(
                        ft.Icons.ADD,
                        color="#FFFFFF",
                        size=27,
                    ),
                    width=54,
                    height=54,
                    alignment=ft.Alignment(0, 0),
                    bgcolor="#4F772D",
                    border_radius=27,
                ),

                ft.Column(
                    [
                        ft.Icon(
                            ft.Icons.GROUP_OUTLINED,
                            color="#7A8275",
                            size=23,
                        ),
                        ft.Text(
                            "Community",
                            size=11,
                            color="#7A8275",
                        ),
                    ],
                    spacing=2,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),

                ft.Column(
                    [
                        ft.Icon(
                            ft.Icons.PERSON_OUTLINE,
                            color="#7A8275",
                            size=23,
                        ),
                        ft.Text(
                            "My Farm",
                            size=11,
                            color="#7A8275",
                        ),
                    ],
                    spacing=2,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
            ],
            alignment=ft.MainAxisAlignment.SPACE_AROUND,
        ),
    )

    # -------------------------------------------------
    # Main screen
    # -------------------------------------------------

    post_list = ft.Column(
        [
            create_post(post)
            for post in posts
        ],
        spacing=0,
    )

    body = ft.Column(
        [
            header,
            search,
            ft.Container(height=14),
            categories,
            ft.Container(height=18),
            post_list,
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    return ft.Column(
        [
            body,
            bottom_navigation,
        ],
        spacing=0,
        expand=True,
    )