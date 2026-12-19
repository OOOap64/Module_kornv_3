from nicegui import ui

ui.colors(primary='#1565C0')
ui.label("Catalog of goods").classes('text-3xl font-bold')
with ui.card().classes('w-64'):
    ui.label("Information").classes('text-xl')
    ui.label('Good').classes('tezt-green-600')
ui.button('Delete', color='red')
ui.button('Add', icon='add')
with ui.card().classes("p-1"):
    ui.label("Testing")
with ui.card():#.classes("p-1"):
    ui.label("Testing").classes("text-lime-600 bg-black-100")

m=[
    {"name":"AA", "contains":True},
    {"name":"AA", "contains":True},
    {"name":"AA", "contains":False},
    {"name":"AA", "contains":False},
    {"name":"AA", "contains":False},
    {"name":"AA", "contains":True},
]
with ui.card():
    for i in m:
        if i["contains"]:
            ui.label(i["name"]).classes("text-lime-600")
        else:
            ui.label(i["name"]).classes("text-red-600")

ui.run()
