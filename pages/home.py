import customtkinter as ctk

class HomePage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)
        
        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)
        self.test_label = ctk.CTkLabel(master=self, text="home")
        self.test_label.grid()