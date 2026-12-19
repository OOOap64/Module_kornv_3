from nicegui import ui 

name=ui.input("Name")
prc=ui.number("Price", min=0)
qn=ui.number("Quantity", min=0)
cat=ui.select([
    "PC", "Monitpr", "Acsesuar"
])
ui.label(name.value)
ui.checkbox("SSSSS")
ui.run()
