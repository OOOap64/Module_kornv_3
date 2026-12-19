from nicegui import ui
@ui.page('/')
def main_page():
    ui.label("Home page")
    ui.link("About us", "/about")
    ui.button("Redirect", on_click=lambda : ui.navigate.to('/catalog'))

@ui.page('/catalog')
def cat_pg():
    ui.label("Catalog")
    ui.button("Return to home", on_click=lambda: ui.navigate.to('/'))

@ui.page("/about")
def about():
    ui.link("To home", "/")
    ui.label("We created that application")
ui.run()
