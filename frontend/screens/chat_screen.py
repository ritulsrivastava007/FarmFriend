import flet as ft


def chat_screen(page: ft.Page, navigate):

    page.bgcolor = "#F7F9F2"
    page.padding = 0

    # -------------------------------------------------
    # Header
    # -------------------------------------------------

    header = ft.Container(
        height=70,
        padding=ft.Padding.symmetric(horizontal=16),
        bgcolor="#FFFFFF",
        content=ft.Row(
            [
                ft.Column(
                    [
                        ft.Text(
                            "FarmFriend",
                            size=12,
                            color="#7A8275",
                        ),
                        ft.Text(
                            "Community",
                            size=21,
                            weight=ft.FontWeight.BOLD,
                            color="#263522",
                        ),
                    ],
                    spacing=2,
                    expand=True,
                ),

                ft.IconButton(
                    icon=ft.Icons.NOTIFICATIONS_NONE_OUTLINED,
                    icon_color="#31572C",
                    icon_size=25,
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Search
    # -------------------------------------------------

    search_box = ft.Container(
        width=390,
        height=50,
        bgcolor="#FFFFFF",
        border_radius=14,
        border=ft.Border.all(1, "#E1E6DC"),
        padding=ft.Padding.symmetric(horizontal=14),
        content=ft.Row(
            [
                ft.Icon(
                    ft.Icons.SEARCH,
                    size=21,
                    color="#7A8275",
                ),

                ft.Text(
                    "Search farming questions, crops...",
                    size=13,
                    color="#8A9184",
                ),
            ],
        ),
    )

    # -------------------------------------------------
    # Category Filters
    # -------------------------------------------------

    filters = ft.Row(
        [
            ft.Container(
                content=ft.Text(
                    "For You",
                    size=11,
                    weight=ft.FontWeight.BOLD,
                    color="#FFFFFF",
                ),
                bgcolor="#4F772D",
                padding=ft.Padding.symmetric(
                    horizontal=14,
                    vertical=8,
                ),
                border_radius=18,
            ),

            ft.Container(
                content=ft.Text(
                    "🌱 Crops",
                    size=11,
                    color="#31572C",
                ),
                bgcolor="#EAF2E3",
                padding=ft.Padding.symmetric(
                    horizontal=13,
                    vertical=8,
                ),
                border_radius=18,
            ),

            ft.Container(
                content=ft.Text(
                    "💧 Irrigation",
                    size=11,
                    color="#31572C",
                ),
                bgcolor="#EAF2E3",
                padding=ft.Padding.symmetric(
                    horizontal=13,
                    vertical=8,
                ),
                border_radius=18,
            ),

            ft.Container(
                content=ft.Text(
                    "🐛 Pests",
                    size=11,
                    color="#31572C",
                ),
                bgcolor="#EAF2E3",
                padding=ft.Padding.symmetric(
                    horizontal=13,
                    vertical=8,
                ),
                border_radius=18,
            ),

            ft.Container(
                content=ft.Text(
                    "🌾 Methods",
                    size=11,
                    color="#31572C",
                ),
                bgcolor="#EAF2E3",
                padding=ft.Padding.symmetric(
                    horizontal=13,
                    vertical=8,
                ),
                border_radius=18,
            ),
        ],
        spacing=8,
        scroll=ft.ScrollMode.AUTO,
    )

    # -------------------------------------------------
    # Create Post Button
    # -------------------------------------------------

    create_post_button = ft.Container(
        width=390,
        height=54,
        bgcolor="#4F772D",
        border_radius=15,
        padding=ft.Padding.symmetric(horizontal=16),
        on_click=lambda e: navigate("create_post"),
        content=ft.Row(
            [
                ft.Container(
                    content=ft.Text(
                        "+",
                        size=23,
                        color="#FFFFFF",
                    ),
                    width=32,
                    height=32,
                    alignment=ft.Alignment(0, 0),
                    bgcolor="#6B8E4E",
                    border_radius=16,
                ),

                ft.Text(
                    "Share something with farmers...",
                    size=13,
                    color="#FFFFFF",
                ),

                ft.Container(expand=True),

                ft.Icon(
                    ft.Icons.EDIT_OUTLINED,
                    color="#FFFFFF",
                    size=21,
                ),
            ],
            spacing=9,
        ),
    )

    # -------------------------------------------------
    # Community Post Data
    # -------------------------------------------------

    posts = [
        {
            "initial": "S",
            "name": "Suresh Kumar",
            "location": "Pune, Maharashtra",
            "time": "2 hours ago",
            "crop": "Tomato",
            "emoji": "🍅",
            "title": (
                "Has anyone tried drip irrigation "
                "for tomatoes on black soil?"
            ),
            "description": (
                "I have around 2 acres of tomatoes. Water availability "
                "has been difficult this season, so I'm thinking about "
                "installing drip irrigation."
            ),
            "replies": "12 replies",
            "tried": "4 farmers tried this",
        },
        {
            "initial": "R",
            "name": "Ramesh Patil",
            "location": "Nashik, Maharashtra",
            "time": "5 hours ago",
            "crop": "Onion",
            "emoji": "🧅",
            "title": (
                "What is the best way to store onions "
                "after harvesting?"
            ),
            "description": (
                "Looking for a low-cost storage method that can "
                "help reduce spoilage during the next few months."
            ),
            "replies": "8 replies",
            "tried": "6 farmers shared methods",
        },
        {
            "initial": "A",
            "name": "Amit Singh",
            "location": "Ludhiana, Punjab",
            "time": "Yesterday",
            "crop": "Wheat",
            "emoji": "🌾",
            "title": (
                "Sharing my wheat irrigation schedule "
                "for this season."
            ),
            "description": (
                "This schedule worked well on my farm last season. "
                "Sharing it here in case it helps someone."
            ),
            "replies": "15 replies",
            "tried": "11 farmers found this useful",
        },
    ]

    # -------------------------------------------------
    # Post Card
    # -------------------------------------------------

    def post_card(post):

        def open_post(e):
            navigate("post_details")

        def open_profile(e):
            navigate("farmer_profile")

        farmer_header = ft.Container(
            padding=4,
            border_radius=10,
            on_click=open_profile,
            content=ft.Row(
                [
                    ft.Container(
                        content=ft.Text(
                            post["initial"],
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color="#FFFFFF",
                        ),
                        width=38,
                        height=38,
                        alignment=ft.Alignment(0, 0),
                        bgcolor="#6B8E4E",
                        border_radius=19,
                    ),

                    ft.Column(
                        [
                            ft.Text(
                                post["name"],
                                size=13,
                                weight=ft.FontWeight.BOLD,
                                color="#263522",
                            ),

                            ft.Text(
                                f'{post["location"]} • {post["time"]}',
                                size=10,
                                color="#7A8275",
                            ),
                        ],
                        spacing=2,
                        expand=True,
                    ),

                    ft.Text(
                        post["emoji"],
                        size=20,
                    ),
                ],
                spacing=9,
            ),
        )

        post_content = ft.Container(
            on_click=open_post,
            content=ft.Column(
                [
                    ft.Container(height=10),

                    ft.Container(
                        content=ft.Text(
                            post["crop"],
                            size=10,
                            weight=ft.FontWeight.BOLD,
                            color="#4F772D",
                        ),
                        padding=ft.Padding.symmetric(
                            horizontal=10,
                            vertical=5,
                        ),
                        bgcolor="#EAF2E3",
                        border_radius=14,
                    ),

                    ft.Container(height=9),

                    ft.Text(
                        post["title"],
                        size=15,
                        weight=ft.FontWeight.BOLD,
                        color="#263522",
                    ),

                    ft.Container(height=7),

                    ft.Text(
                        post["description"],
                        size=12,
                        color="#5C6657",
                    ),

                    ft.Container(height=13),

                    ft.Row(
                        [
                            ft.Text(
                                f'💬 {post["replies"]}',
                                size=10,
                                color="#6B755F",
                            ),

                            ft.Container(expand=True),

                            ft.Text(
                                f'🌱 {post["tried"]}',
                                size=10,
                                color="#4F772D",
                            ),
                        ]
                    ),
                ]
            ),
        )

        return ft.Container(
            width=390,
            padding=15,
            bgcolor="#FFFFFF",
            border_radius=16,
            border=ft.Border.all(1, "#E1E6DC"),
            content=ft.Column(
                [
                    farmer_header,
                    post_content,
                ],
            ),
        )

    # -------------------------------------------------
    # Nearby Farmers Banner
    # -------------------------------------------------

    nearby_banner = ft.Container(
        width=390,
        padding=15,
        bgcolor="#EAF2E3",
        border_radius=15,
        content=ft.Row(
            [
                ft.Text(
                    "📍",
                    size=25,
                ),

                ft.Column(
                    [
                        ft.Text(
                            "Farmers near you",
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color="#31572C",
                        ),

                        ft.Text(
                            "24 farmers are active in your area.",
                            size=10,
                            color="#5C6657",
                        ),
                    ],
                    spacing=3,
                    expand=True,
                ),

                ft.Icon(
                    ft.Icons.CHEVRON_RIGHT,
                    color="#4F772D",
                    size=21,
                ),
            ],
            spacing=9,
        ),
    )

    # -------------------------------------------------
    # Main Content
    # -------------------------------------------------

    body = ft.Column(
        [
            header,

            ft.Container(height=12),

            search_box,

            ft.Container(height=10),

            filters,

            ft.Container(height=14),

            create_post_button,

            ft.Container(height=14),

            nearby_banner,

            ft.Container(height=18),

            ft.Row(
                [
                    ft.Text(
                        "COMMUNITY DISCUSSIONS",
                        size=11,
                        weight=ft.FontWeight.BOLD,
                        color="#7A8275",
                    ),

                    ft.Container(expand=True),

                    ft.Text(
                        "Latest",
                        size=11,
                        color="#4F772D",
                        weight=ft.FontWeight.BOLD,
                    ),
                ],
                width=390,
            ),

            ft.Container(height=10),

            *[
                post_card(post)
                for post in posts
            ],

            ft.Container(height=25),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    return body