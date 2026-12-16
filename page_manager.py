import customtkinter as ctk

class PageManager(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        self.master = master
        self.pages = {}
        self._current_page = None
        self._current_page_name = None
        self._page_change_callbacks = []

        # Permette alle pagine di espandersi
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
    
    def on_page_change(self, callback):
        if callback not in self._page_change_callbacks:
            self._page_change_callbacks.append(callback)
            
    def add_page(self, name, page_class):
        if name in self.pages:
            return
        page = page_class(self)
        page.grid(row=0, column=0, sticky="nsew")
        self.pages[name] = page
        
    def remove_page(self, name):
        """Rimuove una pagina dal manager."""
        if name in self.pages:
            self.pages[name].destroy()
            del self.pages[name]

    def show_page(self, name):
        """Mostra solo la pagina selezionata."""
        if name not in self.pages:
            return

        # Se la pagina è già visibile, non fare nulla
        if self._current_page == self.pages[name]:
            return

        # Nasconde tutte le altre pagine
        for page in self.pages.values():
            page.grid_remove()

        # Mostra solo quella selezionata
        self.pages[name].grid()
        self._current_page = self.pages[name]
        self._current_page_name = name
        for callback in self._page_change_callbacks:
            try:
                callback(name)
            except Exception as e:
                print(f"Error in page change callback {callback}: {e}")
