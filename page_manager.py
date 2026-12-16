import customtkinter as ctk
import logging

class PageManager(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        self.pages = {}
        self._current_page = None
        self._page_change_callbacks = []

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

    def on_page_change(self, callback):
        if callback not in self._page_change_callbacks:
            self._page_change_callbacks.append(callback)
            
    def add_page(self, name, page_class):
        if name in self.pages:
            return
        if not issubclass(page_class, ctk.CTkFrame):
            raise TypeError(f"{page_class} is not a CTkFrame subclass")
        page = page_class(self)
        page.grid(row=0, column=0, sticky="nsew")
        self.pages[name] = page

    def remove_page(self, name):
        page = self.pages.pop(name, None)
        if page:
            page.destroy()
            if self._current_page == page:
                self._current_page = None
                self._notify_page_change(None)

    def show_page(self, name):
        if name not in self.pages:
            return
        if self._current_page is self.pages[name]:
            return
        for p in self.pages.values():
            p.grid_remove()
        page = self.pages[name]
        page.grid(row=0, column=0, sticky="nsew")
        self._current_page = page
        self._notify_page_change(name)

    def _notify_page_change(self, name):
        for cb in self._page_change_callbacks:
            try:
                cb(name)
            except Exception as e:
                logging.exception("page change callback failed", exc_info=e)
