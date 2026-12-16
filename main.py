import customtkinter as ctk
from window_manager import App
from page_manager import PageManager
from pages.home import HomePage
from pages.settings import SettingsPage


app = App()
app.setup(app=app, app_size="1024x724", app_title="Glico V2")

app.grid_rowconfigure(0, weight=1)
app.grid_columnconfigure(1, weight=1)

controls = ctk.CTkFrame(app)
controls.grid(row=0, column=0, sticky="ns")

page_manager = PageManager(app)
page_manager.grid(row=0, column=1, sticky="nsew")
page_manager.add_page("home", HomePage)
page_manager.add_page("settings", SettingsPage)
page_manager.show_page("home")

app.spawn_btn(count=2, 
              master=controls, 
              btn_name=["home", "settings"], 
              actions=[
        lambda: page_manager.show_page("home"),
        lambda: page_manager.show_page("settings"),
    ],)

app.mainloop()