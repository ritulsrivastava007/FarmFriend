import flet as ft


def post_details_screen(page: ft.Page, navigate):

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
                    "Discussion",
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
    # Clickable Farmer Header
    # -------------------------------------------------

    farmer_header = ft.Container(
        padding=5,
        border_radius=12,
        on_click=lambda e: navigate("farmer_profile"),
        content=ft.Row(
            [
                ft.Container(
                    content=ft.Text(
                        "S",
                        size=14,
                        weight=ft.FontWeight.BOLD,
                        color="#FFFFFF",
                    ),
                    width=40,
                    height=40,
                    alignment=ft.Alignment(0, 0),
                    bgcolor="#6B8E4E",
                    border_radius=20,
                ),

                ft.Column(
                    [
                        ft.Text(
                            "Suresh Kumar",
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color="#263522",
                        ),

                        ft.Text(
                            "Pune, Maharashtra • 2 hours ago",
                            size=10,
                            color="#7A8275",
                        ),
                    ],
                    spacing=2,
                    expand=True,
                ),

                ft.Text(
                    "🍅",
                    size=22,
                ),
            ],
            spacing=10,
        ),
    )

    # -------------------------------------------------
    # Original Post
    # -------------------------------------------------

    original_post = ft.Container(
        width=390,
        padding=17,
        bgcolor="#FFFFFF",
        border_radius=16,
        border=ft.Border.all(1, "#E1E6DC"),
        content=ft.Column(
            [
                farmer_header,

                ft.Container(height=14),

                ft.Container(
                    content=ft.Text(
                        "Tomato",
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

                ft.Container(height=10),

                ft.Text(
                    "Has anyone tried drip irrigation for tomatoes "
                    "on black soil? Looking for some advice.",
                    size=16,
                    color="#263522",
                ),

                ft.Container(height=12),

                ft.Text(
                    "I have around 2 acres of tomatoes. Water availability "
                    "has been a little difficult this season, so I'm thinking "
                    "about installing drip irrigation.",
                    size=13,
                    color="#5C6657",
                ),

                ft.Container(height=15),

                ft.Row(
                    [
                        ft.Text(
                            "💬 12 replies",
                            size=11,
                            color="#6B755F",
                        ),

                        ft.Container(expand=True),

                        ft.Text(
                            "👨‍🌾 4 farmers tried this",
                            size=11,
                            color="#4F772D",
                        ),
                    ]
                ),
            ]
        ),
    )

    # -------------------------------------------------
    # Community Experiment Banner
    # -------------------------------------------------

    experiment_banner = ft.Container(
        width=390,
        padding=16,
        bgcolor="#EAF2E3",
        border_radius=15,
        content=ft.Row(
            [
                ft.Text(
                    "🧪",
                    size=27,
                ),

                ft.Column(
                    [
                        ft.Text(
                            "Have you tried this?",
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color="#31572C",
                        ),

                        ft.Text(
                            "Share your experience to help other farmers.",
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
    # Try This Button
    # -------------------------------------------------

    try_button = ft.Container(
        width=390,
        height=55,
        bgcolor="#4F772D",
        border_radius=14,
        alignment=ft.Alignment(0, 0),
        content=ft.Row(
            [
                ft.Text(
                    "🌱",
                    size=21,
                ),

                ft.Text(
                    "I Tried This Method",
                    size=16,
                    weight=ft.FontWeight.BOLD,
                    color="#FFFFFF",
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=8,
        ),
        on_click=lambda e: navigate("share_experience"),
    )

    # -------------------------------------------------
    # Comments
    # -------------------------------------------------

    comments = [
        {
            "initial": "R",
            "name": "Ramesh Patil",
            "location": "Nashik",
            "text": (
                "Yes, I have been using drip irrigation for almost "
                "two seasons. It helped reduce water usage."
            ),
        },
        {
            "initial": "A",
            "name": "Amit Singh",
            "location": "Punjab",
            "text": (
                "How much did the setup cost per acre? "
                "I'm also considering it."
            ),
        },
        {
            "initial": "V",
            "name": "Vijay More",
            "location": "Ahmednagar",
            "text": (
                "For black soil, make sure you don't over-irrigate. "
                "Shorter irrigation cycles worked better for me."
            ),
        },
    ]

    # -------------------------------------------------
    # Comment Card
    # -------------------------------------------------

    def comment_card(comment):

        return ft.Container(
            width=390,
            padding=14,
            bgcolor="#FFFFFF",
            border_radius=14,
            border=ft.Border.all(1, "#E1E6DC"),
            content=ft.Row(
                [
                    ft.Container(
                        content=ft.Text(
                            comment["initial"],
                            size=12,
                            weight=ft.FontWeight.BOLD,
                            color="#FFFFFF",
                        ),
                        width=34,
                        height=34,
                        alignment=ft.Alignment(0, 0),
                        bgcolor="#7A965C",
                        border_radius=17,
                    ),

                    ft.Column(
                        [
                            ft.Row(
                                [
                                    ft.Text(
                                        comment["name"],
                                        size=12,
                                        weight=ft.FontWeight.BOLD,
                                        color="#263522",
                                    ),

                                    ft.Text(
                                        comment["location"],
                                        size=10,
                                        color="#7A8275",
                                    ),
                                ],
                                spacing=7,
                            ),

                            ft.Container(height=4),

                            ft.Text(
                                comment["text"],
                                size=12,
                                color="#5C6657",
                            ),
                        ],
                        spacing=0,
                        expand=True,
                    ),
                ],
                spacing=10,
            ),
        )

    # -------------------------------------------------
    # Comment Input
    # -------------------------------------------------

    comment_input = ft.TextField(
        hint_text="Share your experience...",
        expand=True,
        height=48,
        border_radius=14,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
        text_size=13,
    )

    # -------------------------------------------------
    # Send Button
    # -------------------------------------------------

    send_button = ft.Container(
        width=48,
        height=48,
        bgcolor="#4F772D",
        border_radius=14,
        alignment=ft.Alignment(0, 0),
        content=ft.Icon(
            ft.Icons.SEND,
            color="#FFFFFF",
            size=20,
        ),
    )

    # -------------------------------------------------
    # Comment Bar
    # -------------------------------------------------

    comment_bar = ft.Container(
        width=390,
        bgcolor="#F7F9F2",
        padding=ft.Padding.symmetric(
            vertical=8,
        ),
        content=ft.Row(
            [
                comment_input,
                send_button,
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

            original_post,

            ft.Container(height=12),

            experiment_banner,

            ft.Container(height=10),

            try_button,

            ft.Container(height=20),

            ft.Text(
                "FARMER EXPERIENCES",
                size=11,
                weight=ft.FontWeight.BOLD,
                color="#7A8275",
                width=390,
            ),

            ft.Container(height=10),

            *[
                comment_card(comment)
                for comment in comments
            ],

            ft.Container(height=10),

            comment_bar,

            ft.Container(height=15),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    return body