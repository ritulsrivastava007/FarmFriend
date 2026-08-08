import flet as ft


def sell_crop_screen(page: ft.Page, navigate):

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
                    on_click=lambda e: navigate("market"),
                ),

                ft.Text(
                    "Sell Your Crop",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color="#263522",
                ),

                ft.Container(expand=True),
            ]
        ),
    )

    # -------------------------------------------------
    # Intro Banner
    # -------------------------------------------------

    intro = ft.Container(
        width=390,
        padding=16,
        bgcolor="#EAF2E3",
        border_radius=15,
        content=ft.Row(
            [
                ft.Text(
                    "🌾",
                    size=29,
                ),

                ft.Column(
                    [
                        ft.Text(
                            "Sell directly to the community",
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color="#31572C",
                        ),

                        ft.Text(
                            "List your crop and connect with interested buyers.",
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
    # Crop Selection
    # -------------------------------------------------

    crop_dropdown = ft.Dropdown(
        label="Crop",
        hint_text="Select your crop",
        width=390,
        options=[
            ft.DropdownOption("Tomato"),
            ft.DropdownOption("Onion"),
            ft.DropdownOption("Wheat"),
            ft.DropdownOption("Rice"),
            ft.DropdownOption("Soybean"),
            ft.DropdownOption("Cotton"),
            ft.DropdownOption("Sugarcane"),
            ft.DropdownOption("Other"),
        ],
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
    )

    # -------------------------------------------------
    # Quantity
    # -------------------------------------------------

    quantity_field = ft.TextField(
        label="Quantity",
        hint_text="Example: 500",
        width=235,
        keyboard_type=ft.KeyboardType.NUMBER,
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
        text_size=14,
    )

    unit_dropdown = ft.Dropdown(
        label="Unit",
        width=145,
        value="kg",
        options=[
            ft.DropdownOption("kg"),
            ft.DropdownOption("quintal"),
            ft.DropdownOption("tonne"),
            ft.DropdownOption("bags"),
        ],
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
    )

    quantity_row = ft.Row(
        [
            quantity_field,
            unit_dropdown,
        ],
        spacing=10,
    )

    # -------------------------------------------------
    # Price
    # -------------------------------------------------

    price_field = ft.TextField(
        label="Expected price",
        hint_text="Example: 24",
        prefix_text="₹ ",
        width=390,
        keyboard_type=ft.KeyboardType.NUMBER,
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
        text_size=14,
    )

    # -------------------------------------------------
    # Location
    # -------------------------------------------------

    location_field = ft.TextField(
        label="Pickup / Farm location",
        hint_text="Example: Nashik, Maharashtra",
        width=390,
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
        text_size=13,
    )

    # -------------------------------------------------
    # Harvest Date
    # -------------------------------------------------

    harvest_date_field = ft.TextField(
        label="Expected harvest / availability",
        hint_text="Example: 25 August 2026",
        width=390,
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
        text_size=13,
    )

    # -------------------------------------------------
    # Crop Quality
    # -------------------------------------------------

    quality_dropdown = ft.Dropdown(
        label="Crop quality",
        hint_text="Select quality",
        width=390,
        options=[
            ft.DropdownOption("Premium"),
            ft.DropdownOption("Good"),
            ft.DropdownOption("Standard"),
        ],
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
    )

    # -------------------------------------------------
    # Additional Details
    # -------------------------------------------------

    details_field = ft.TextField(
        label="Additional details",
        hint_text=(
            "Tell buyers anything important about your crop..."
        ),
        width=390,
        min_lines=4,
        max_lines=7,
        multiline=True,
        border_radius=14,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
        text_size=13,
    )

    # -------------------------------------------------
    # Photo Upload
    # -------------------------------------------------

    photo_box = ft.Container(
        width=390,
        height=105,
        bgcolor="#FFFFFF",
        border_radius=14,
        border=ft.Border.all(1, "#D8DED2"),
        alignment=ft.Alignment(0, 0),
        content=ft.Row(
            [
                ft.Icon(
                    ft.Icons.ADD_A_PHOTO_OUTLINED,
                    color="#4F772D",
                    size=27,
                ),

                ft.Column(
                    [
                        ft.Text(
                            "Add crop photos",
                            size=13,
                            weight=ft.FontWeight.BOLD,
                            color="#31572C",
                        ),

                        ft.Text(
                            "Photos help buyers understand your crop",
                            size=10,
                            color="#7A8275",
                        ),
                    ],
                    spacing=3,
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=10,
        ),
    )

    # -------------------------------------------------
    # Buyer Contact Preference
    # -------------------------------------------------

    contact_dropdown = ft.Dropdown(
        label="Preferred contact",
        width=390,
        value="FarmFriend message",
        options=[
            ft.DropdownOption("FarmFriend message"),
            ft.DropdownOption("Phone call"),
        ],
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
    )

    # -------------------------------------------------
    # Publish Listing
    # -------------------------------------------------

    def publish_listing(e):

        fields = [
            crop_dropdown,
            quantity_field,
            price_field,
            location_field,
        ]

        valid = True

        for field in fields:
            field.error_text = None

        if not crop_dropdown.value:
            crop_dropdown.error_text = "Select your crop"
            valid = False

        if not quantity_field.value:
            quantity_field.error_text = "Enter quantity"
            valid = False

        if not price_field.value:
            price_field.error_text = "Enter expected price"
            valid = False

        if not location_field.value:
            location_field.error_text = "Enter location"
            valid = False

        if not valid:
            page.update()
            return

        page.snack_bar = ft.SnackBar(
            content=ft.Text(
                "🌾 Your crop has been listed on Farm Market!"
            )
        )

        page.snack_bar.open = True

        page.update()

    publish_button = ft.Container(
        width=390,
        height=58,
        bgcolor="#4F772D",
        border_radius=15,
        alignment=ft.Alignment(0, 0),
        content=ft.Row(
            [
                ft.Icon(
                    ft.Icons.STORE_OUTLINED,
                    color="#FFFFFF",
                    size=22,
                ),

                ft.Text(
                    "Publish Crop Listing",
                    size=17,
                    weight=ft.FontWeight.BOLD,
                    color="#FFFFFF",
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=8,
        ),
        on_click=publish_listing,
    )

    # -------------------------------------------------
    # Main Content
    # -------------------------------------------------

    body = ft.Column(
        [
            header,

            ft.Container(height=12),

            intro,

            ft.Container(height=16),

            ft.Text(
                "CROP DETAILS",
                size=11,
                weight=ft.FontWeight.BOLD,
                color="#7A8275",
                width=390,
            ),

            ft.Container(height=9),

            crop_dropdown,

            ft.Container(height=12),

            quantity_row,

            ft.Container(height=12),

            price_field,

            ft.Container(height=12),

            quality_dropdown,

            ft.Container(height=18),

            ft.Text(
                "LOCATION & AVAILABILITY",
                size=11,
                weight=ft.FontWeight.BOLD,
                color="#7A8275",
                width=390,
            ),

            ft.Container(height=9),

            location_field,

            ft.Container(height=12),

            harvest_date_field,

            ft.Container(height=18),

            ft.Text(
                "ADDITIONAL INFORMATION",
                size=11,
                weight=ft.FontWeight.BOLD,
                color="#7A8275",
                width=390,
            ),

            ft.Container(height=9),

            details_field,

            ft.Container(height=12),

            photo_box,

            ft.Container(height=12),

            contact_dropdown,

            ft.Container(height=20),

            publish_button,

            ft.Container(height=25),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    return body