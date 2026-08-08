import flet as ft


def farm_setup_screen(page: ft.Page):

    page.bgcolor = "#F7F9F2"
    page.padding = 0

    # -----------------------------
    # Input fields
    # -----------------------------

    location_field = ft.TextField(
        label="Farm location",
        hint_text="Village / City / District",
        width=330,
        height=58,
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        text_size=16,
        bgcolor="#FFFFFF",
    )

    farm_size_field = ft.TextField(
        label="Farm size",
        hint_text="Example: 3 acres",
        width=330,
        height=58,
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        text_size=16,
        bgcolor="#FFFFFF",
    )

    # -----------------------------
    # Dropdowns
    # -----------------------------

    soil_dropdown = ft.Dropdown(
        label="Soil type",
        hint_text="Select soil type",
        width=330,
        options=[
            ft.DropdownOption("Black Soil"),
            ft.DropdownOption("Red Soil"),
            ft.DropdownOption("Alluvial Soil"),
            ft.DropdownOption("Laterite Soil"),
            ft.DropdownOption("Other"),
        ],
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
        text_size=16,
    )

    water_dropdown = ft.Dropdown(
        label="Water availability",
        hint_text="Select availability",
        width=330,
        options=[
            ft.DropdownOption("Low"),
            ft.DropdownOption("Moderate"),
            ft.DropdownOption("Good"),
            ft.DropdownOption("Very Good"),
        ],
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
        text_size=16,
    )

    crop_dropdown = ft.Dropdown(
        label="Current crop",
        hint_text="Select your crop",
        width=330,
        options=[
            ft.DropdownOption("Rice"),
            ft.DropdownOption("Wheat"),
            ft.DropdownOption("Cotton"),
            ft.DropdownOption("Sugarcane"),
            ft.DropdownOption("Soybean"),
            ft.DropdownOption("Onion"),
            ft.DropdownOption("Tomato"),
            ft.DropdownOption("Other"),
        ],
        border_radius=12,
        border_color="#D8DED2",
        focused_border_color="#4F772D",
        bgcolor="#FFFFFF",
        text_size=16,
    )

    # -----------------------------
    # Continue
    # -----------------------------

    def continue_clicked(e):

        if not location_field.value:
            location_field.error_text = "Please enter your farm location"
            page.update()
            return

        if not farm_size_field.value:
            farm_size_field.error_text = "Please enter your farm size"
            page.update()
            return

        print("Farm setup completed")

    continue_button = ft.Container(
        content=ft.Text(
            "Save Farm Details  →",
            size=18,
            weight=ft.FontWeight.BOLD,
            color="#FFFFFF",
        ),
        width=330,
        height=58,
        alignment=ft.Alignment(0, 0),
        bgcolor="#4F772D",
        border_radius=14,
        on_click=continue_clicked,
    )

    # -----------------------------
    # Main content
    # -----------------------------

    content = ft.Column(
        [
            ft.Container(height=25),

            ft.Row(
                [
                    ft.IconButton(
                        icon=ft.Icons.ARROW_BACK,
                        icon_color="#31572C",
                        icon_size=25,
                        on_click=lambda e: print("Go back"),
                    )
                ],
                width=330,
            ),

            ft.Container(height=5),

            ft.Text(
                "Tell us about your farm",
                size=27,
                weight=ft.FontWeight.BOLD,
                color="#31572C",
                text_align=ft.TextAlign.CENTER,
            ),

            ft.Container(height=7),

            ft.Text(
                "This helps FarmFriend personalize your experience.",
                size=15,
                color="#5C6657",
                text_align=ft.TextAlign.CENTER,
            ),

            ft.Container(height=25),

            location_field,

            ft.Container(height=12),

            farm_size_field,

            ft.Container(height=12),

            soil_dropdown,

            ft.Container(height=12),

            water_dropdown,

            ft.Container(height=12),

            crop_dropdown,

            ft.Container(height=25),

            continue_button,

            ft.Container(height=15),

            ft.Text(
                "You can update these details anytime.",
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