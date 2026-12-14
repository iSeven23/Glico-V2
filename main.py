from window_manager import App

app = App()
app.setup(app=app, app_size="1024x724", app_title="Glico V2")

app.spawn_btn(count=10, master=app, btn_name=["1","2","3","4","5","6","7"])

app.mainloop()