from nicegui import ui 

name=ui.input("Name")
prc=ui.number("Price", min=0)
qn=ui.number("Quantity", min=0)
cat=ui.select([
    "PC", "Monitpr", "Acsesuar"
])
ui.label(name.value)
ui.label("""
Скотч двухсторонний, наноскотч OfficeSpace, 20 мм x 1 мм x 5 м, узкий, многоразовый, без следов
""")

ui.checkbox("Товар в наличий")
ui.run()
