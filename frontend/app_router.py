import flet as ft

from screens.home_screen import home_screen
from screens.chat_screen import chat_screen
from screens.crop_advisor_screen import crop_advisor_screen
from screens.market_screen import market_screen
from screens.sell_crop_screen import sell_crop_screen
from screens.profile_setup_screen import profile_setup_screen
from screens.create_post_screen import create_post_screen
from screens.post_details_screen import post_details_screen
from screens.farmer_profile_screen import farmer_profile_screen
from screens.method_result_screen import method_result_screen
from screens.share_experience_screen import share_experience_screen
from screens.profile_screen import profile_screen
from screens.language_screen import language_screen


class AppRouter:

    def __init__(self, page: ft.Page):

        self.page = page

        self.routes = {
            "home": self.show_home,
            "chat": self.show_chat,
            "advisor": self.show_advisor,
            "market": self.show_market,
            "sell": self.show_sell,
            "profile": self.show_profile,
            "create_post": self.show_create_post,
            "post_details": self.show_post_details,
            "farmer_profile": self.show_farmer_profile,
            "method_result": self.show_method_result,
            "share_experience": self.show_share_experience,
            "profile": self.show_profile,
            "language": self.show_language,
        }

    # -------------------------------------------------
    # Navigation
    # -------------------------------------------------

    def navigate(self, route):

        if route in self.routes:
            self.routes[route]()
        else:
            print(f"Unknown route: {route}")

    # -------------------------------------------------
    # Clear current screen
    # -------------------------------------------------

    def clear_page(self):

        self.page.controls.clear()

    # -------------------------------------------------
    # Home
    # -------------------------------------------------

    def show_home(self):

        self.clear_page()

        self.page.add(
            home_screen(
                self.page,
                self.navigate
            )
        )

        self.page.update()

    # -------------------------------------------------
    # Community
    # -------------------------------------------------

    def show_chat(self):

        self.clear_page()

        self.page.add(
            chat_screen(
                self.page,
                self.navigate
            )
        )

        self.page.update()

    # -------------------------------------------------
    # Crop Advisor
    # -------------------------------------------------

    def show_advisor(self):

        self.clear_page()

        self.page.add(
            crop_advisor_screen(
                self.page,
                self.navigate
            )
        )

        self.page.update()

    # -------------------------------------------------
    # Market
    # -------------------------------------------------

    def show_market(self):

        self.clear_page()

        self.page.add(
            market_screen(
                self.page,
                self.navigate
            )
        )

        self.page.update()

    # -------------------------------------------------
    # Sell Crop
    # -------------------------------------------------

    def show_sell(self):

        self.clear_page()

        self.page.add(
            sell_crop_screen(
                self.page,
                self.navigate
            )
        )

        self.page.update()

    # -------------------------------------------------
    # Profile
    # -------------------------------------------------

    def show_profile(self):

        self.clear_page()

        self.page.add(
            profile_setup_screen(
                self.page
            )
        )

        self.page.update()

    # -------------------------------------------------
    # Create Post
    # -------------------------------------------------

    def show_create_post(self):

        self.clear_page()

        self.page.add(
            create_post_screen(
                self.page,
                self.navigate
            )
        )

        self.page.update()
    
    def show_post_details(self):

        self.clear_page()

        self.page.add(
            post_details_screen(
                self.page,
                self.navigate
            )
        )

        self.page.update()

    def show_farmer_profile(self):

        self.clear_page()

        self.page.add(
            farmer_profile_screen(
                self.page,
                self.navigate
            )
        )

        self.page.update()

    def show_method_result(self):

        self.clear_page()

        self.page.add(
            method_result_screen(
                self.page,
                self.navigate
            )
        )

        self.page.update()

    def show_share_experience(self):

        self.clear_page()

        self.page.add(
            share_experience_screen(
                self.page,
                self.navigate
            )
        )

        self.page.update()

    def show_profile(self):

        self.clear_page()

        self.page.add(
            profile_screen(
                self.page,
                self.navigate
            )
        )

        self.page.update()

    def show_language(self):

        self.clear_page()

        self.page.add(
            language_screen(
                self.page,
                self.navigate
            )
        )

        self.page.update()