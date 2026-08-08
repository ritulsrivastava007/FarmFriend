import flet as ft


def market_screen(page: ft.Page, navigate):

    page.bgcolor = "#F7F9F2"
    page.padding = 0

    # -------------------------------------------------
    # Sample listings
    # -------------------------------------------------

    listings = [
        {
            "emoji": "🧅",
            "crop": "Fresh Onion",
            "farmer": "Ramesh Patil",
            "location": "Nashik, Maharashtra",
            "quantity": "500 kg",
            "price": "₹24 / kg",
            "status": "Available",
        },
        {
            "emoji": "🍅",
            "crop": "Tomato",
            "farmer": "Suresh Kumar",
            "location": "Pune, Maharashtra",
            "quantity": "300 kg",
            "price": "₹32 / kg",
            "status": "Available",
        },
        {
            "emoji": "🌾",
            "crop": "Wheat",
            "farmer": "Amit Singh",
            "location": "Ludhiana, Punjab",
            "quantity": "1.2 tonnes",
            "price": "₹28 / kg",
            "status": "Available",
        },
    ]

    # -------------------------------------------------
    # Listing card
    # -------------------------------------------------

    def listing_card(item):

        return ft.Container(
            width=390,
            padding=17,
            margin=ft.Margin.only(bottom=12),
            bgcolor="#FFFFFF",
            border_radius=16,
            border=ft.Border.all(1, "#E1E6DC"),
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Container(
                                content=ft.Text(
                                    item["emoji"],
                                    size=30,
                                ),
                                width=55,
                                height=55,
                                alignment=ft.Alignment(0, 0),
                                bgcolor="#EEF4E8",
                                border_radius=15,
                            ),

                            ft.Column(
                                [
                                    ft.Text(
                                        item["crop"],
                                        size=18,
                                        weight=ft.FontWeight.BOLD,
                                        color="#263522",
                                    ),
                                    ft.Text(
                                        item["farmer"],
                                        size=12,
                                        color="#5C6657",
                                    ),
                                    ft.Text(
                                        item["location"],
                                        size=11,
                                        color="#7A8275",
                                    ),
                                ],
                                spacing=2,
                                expand=True,
                            ),

                            ft.Column(
                                [
                                    ft.Text(
                                        item["price"],
                                        size=18,
                                        weight=ft.FontWeight.BOLD,
                                        color="#4F772D",
                                    ),
                                    ft.Text(
                                        item["quantity"],
                                        size=11,
                                        color="#7A8275",
                                    ),
                                ],
                                spacing=2,
                                horizontal_alignment=ft.CrossAxisAlignment.END,
                            ),
                        ],
                        spacing=12,
                    ),

                    ft.Container(height=14),

                    ft.Row(
                        [
                            ft.Container(
                                content=ft.Text(
                                    "✓ Available",
                                    size=11,
                                    weight=ft.FontWeight.BOLD,
                                    color="#4F772D",
                                ),
                                padding=ft.Padding.symmetric(
                                    horizontal=10,
                                    vertical=6,
                                ),
                                bgcolor="#EAF2E3",
                                border_radius=15,
                            ),

                            ft.Container(expand=True),

                            ft.TextButton(
                                content=ft.Text(
                                    "Contact Farmer",
                                    color="#31572C",
                                ),
                                on_click=lambda e: navigate("chat"),
                            ),
                        ]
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
        padding=ft.Padding.symmetric(horizontal=15),
        content=ft.Row(
            [
                ft.Icon(
                    ft.Icons.SEARCH,
                    size=21,
                    color="#7A8275",
                ),
                ft.Text(
                    "Search crops or farmers...",
                    size=14,
                    color="#8A9184",
                ),
            ],
        ),
    )

    # -------------------------------------------------
    # Category filters
    # -------------------------------------------------

    filters = ft.Row(
        [
            ft.Container(
                content=ft.Text(
                    "All",
                    size=12,
                    weight=ft.FontWeight.BOLD,
                    color="#FFFFFF",
                ),
                bgcolor="#4F772D",
                padding=ft.Padding.symmetric(
                    horizontal=15,
                    vertical=8,
                ),
                border_radius=18,
            ),

            ft.Container(
                content=ft.Text(
                    "🌾 Grains",
                    size=12,
                    color="#4F772D",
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
                    "🥬 Vegetables",
                    size=12,
                    color="#4F772D",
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
                    "🍎 Fruits",
                    size=12,
                    color="#4F772D",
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
    # Sell button
    # -------------------------------------------------

    sell_button = ft.Container(
        width=390,
        height=58,
        bgcolor="#4F772D",
        border_radius=15,
        alignment=ft.Alignment(0, 0),
        content=ft.Row(
            [
                ft.Icon(
                    ft.Icons.ADD,
                    color="#FFFFFF",
                    size=23,
                ),
                ft.Text(
                    "Sell My Crop",
                    size=18,
                    weight=ft.FontWeight.BOLD,
                    color="#FFFFFF",
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=8,
        ),
        on_click=lambda e: navigate("sell"),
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
                    on_click=lambda e: navigate("home"),
                ),

                ft.Text(
                    "Farm Market",
                    size=21,
                    weight=ft.FontWeight.BOLD,
                    color="#263522",
                ),

                ft.Container(expand=True),

                ft.IconButton(
                    icon=ft.Icons.FILTER_LIST_OUTLINED,
                    icon_color="#31572C",
                    icon_size=23,
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Market info
    # -------------------------------------------------

    market_info = ft.Container(
        width=390,
        padding=16,
        bgcolor="#EAF2E3",
        border_radius=15,
        content=ft.Row(
            [
                ft.Text(
                    "🌾",
                    size=28,
                ),

                ft.Column(
                    [
                        ft.Text(
                            "Buy directly from farmers",
                            size=15,
                            weight=ft.FontWeight.BOLD,
                            color="#31572C",
                        ),
                        ft.Text(
                            "Find crops shared by the community.",
                            size=12,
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
    # Main content
    # -------------------------------------------------

    body = ft.Column(
        [
            header,

            market_info,

            ft.Container(height=15),

            search_box,

            ft.Container(height=12),

            filters,

            ft.Container(height=18),

            ft.Text(
                "AVAILABLE NEAR YOU",
                size=11,
                weight=ft.FontWeight.BOLD,
                color="#7A8275",
                width=390,
            ),

            ft.Container(height=10),

            *[
                listing_card(item)
                for item in listings
            ],

            sell_button,

            ft.Container(height=25),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    return body