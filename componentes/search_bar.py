import flet as ft


class SearchBar:
    def __init__(self, on_search):
        self.on_search = on_search

        self.search_field = ft.TextField(
            hint_text="Buscar ciudad...",
            prefix_icon=ft.Icons.SEARCH,
            on_submit=self.search_city,
            expand=True
        )

        self.search_button = ft.IconButton(
            icon=ft.Icons.SEARCH,
            on_click=self.search_city,
            tooltip="Buscar"
        )

        self.control = ft.Row([
            self.search_field,
            self.search_button
        ])

    def search_city(self, e):
        city = self.search_field.value.strip()
        if city:
            self.on_search(city)#seach_bar