import customtkinter as ctk
import logging
from collections.abc import Callable
from typing import Any

class PageManager(ctk.CTkFrame):
    def __init__(self, master: ctk.CTk | ctk.CTkFrame) -> None:
        super().__init__(master)
        self.pages: dict[str, ctk.CTkFrame] = {}
        self._current_page: str | None = None
        self._page_change_callbacks: list[Callable[[str | None], object]] = []

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

    def on_page_change(self, callback: Callable[[str | None], object]) -> bool:
        if callback not in self._page_change_callbacks:
            self._page_change_callbacks.append(callback)
            return True
        return False

    def off_page_change(self, callback: Callable[[str | None], object]) -> bool:
        if callback in self._page_change_callbacks:
            self._page_change_callbacks.remove(callback)
            return True
        return False

    def add_page(self, name: str, page_class: type[ctk.CTkFrame], *args: Any, **kwargs: Any,) -> bool:
        if not isinstance(name, str) or not name:
            raise TypeError("page name must be a non-empty string")
        
        if name in self.pages:
            return False
        
        if not isinstance(page_class, type) or not issubclass(page_class, ctk.CTkFrame):
            raise TypeError(f"{page_class} is not a CTkFrame subclass")
        
        page = page_class(self, *args, **kwargs)
        page.grid(row=0, column=0, sticky="nsew")
        self.pages[name] = page
        return True

    def remove_page(self, name: str, fallback: str | None = None) -> bool:
        page = self.pages.pop(name, None)
        if page is None:
            return False

        page.destroy()

        if self._current_page != name:
            return True

        self._current_page = None
        self._notify_page_change(None)

        if fallback is not None:
            self.show_page(fallback)
        return True

    def show_page(self, name: str) -> bool:
        if name not in self.pages:
            return False
        
        if self._current_page == name:
            return True
        
        for page in self.pages.values():
            page.grid_remove()
        
        page = self.pages[name]
        page.grid(row=0, column=0, sticky="nsew")
        
        self._current_page = name
        self._notify_page_change(name)
        return True

    def _notify_page_change(self, name: str | None) -> None:
        for cb in tuple(self._page_change_callbacks):
            try:
                cb(name)
            except Exception:
                logging.exception("Page change callback failed")
