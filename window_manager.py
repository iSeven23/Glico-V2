from typing import Tuple
import customtkinter as ctk

class App(ctk.CTk):
    def __init__(self, fg_color: str | Tuple[str, str] | None = None, **kwargs):
        super().__init__(fg_color, **kwargs)
        self.app_size_fallback = "800x600"
    
    def setup(self, app, app_title: str = "Glico V2", app_theme: str = "system", app_size="800x600"):
        
        ctk.set_appearance_mode(app_theme)
        app.title(app_title)

        try:
            width, height = (int(value) for value in app_size.lower().split("x"))
            if width <= 0 or height <= 0:
                raise ValueError("le dimensioni devono essere positive")
        except (AttributeError, ValueError) as e:
            app_size = self.app_size_fallback
            width, height = (int(value) for value in app_size.lower().split("x"))
            print(f"Errore! {e}, applico i valori di FallBack: {self.app_size_fallback}")

        self._spawn_center(width, height)
    
    def _spawn_center(self, width: int = 800, height: int = 600) -> None:
        try:
            width = int(width)
            height = int(height)
        except (TypeError, ValueError) as e:
            raise ValueError("width e height devono essere numeri interi") from e

        if width <= 0 or height <= 0:
            raise ValueError("width e height devono essere positivi")

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        if screen_width <= 0 or screen_height <= 0:
            raise RuntimeError("impossibile leggere le dimensioni dello schermo")

        center_x = max(0, (screen_width - width) // 2)
        center_y = max(0, (screen_height - height) // 2)
        self.geometry(f"{width}x{height}+{center_x}+{center_y}")

    def spawn_btn(self, master, count=0, btn_name=None, actions=None):
        btn_name = btn_name or [f"Button {i + 1}" for i in range(count)]
        actions = actions or []

        btn_frame = ctk.CTkFrame(master=master)
        for i in range(count):
            action = actions[i] if i < len(actions) else None
            ctk.CTkButton(
                master=btn_frame,
                text=btn_name[i],
                command=action,
            ).grid(column=0, row=i, padx=5, pady=5)

        btn_frame.pack()

    def run_app(self, app) -> None:
        app.mainloop()
