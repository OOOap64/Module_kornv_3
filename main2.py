from nicegui import ui 
ui.label("Application")
ui.button("Press me", on_click=lambda: ui.notify("Hi"))
ui.button("Press me", on_click=lambda: ui.notify("Hi2"))
ui.run(host="127.0.0.1", port=8080)