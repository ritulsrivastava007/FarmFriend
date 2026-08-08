import flet as ft

from app_router import AppRouter


def main(page: ft.Page):

    page.title = "FarmFriend"

    page.window.width = 430
    page.window.height = 850

    page.bgcolor = "#F7F9F2"

    router = AppRouter(page)

    router.show_home()


ft.run(main)