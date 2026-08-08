import flet as ft

from screens.crop_advisor_screen import crop_advisor_screen


def main(page: ft.Page):

    page.title = "FarmFriend"

    page.window.width = 430
    page.window.height = 850

    page.add(
        crop_advisor_screen(page)
    )


ft.run(main)