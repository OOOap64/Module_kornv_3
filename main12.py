
from nicegui import ui
products = [
    {"name":"Monitor", 'cat':'Dsiplay', "price":15000},
    {"name":"Keyboard", 'cat':'Control', "price":2500},
    {"name":"Mouse", 'cat':'Control', "price":1500},
    {"name":"Red Mouse", 'cat':'Control', "price":1600},
]
def sort(d:list, ky:str):
    d=d.sort(key=lambda a:a[ky])
    return d   
#    return [d[i] for i in range(len(d), 0, -1)]
products=sorted(products, key=lambda a:a["price"])

@ui.refreshable
def catalog():
    with ui.row():
        for product in products:
            if search.value.lower() in product['name'].lower() and cat.value.lower() in product['cat'].lower() :
                with ui.card():
                    ui.label(product['name'])
                    ui.label(product['cat'])
                    ui.label(f"{product['price']} руб.")
search = ui.input('Name', value='',
                  on_change=lambda: catalog.refresh())
cat = ui.input('Category', value='',
                  on_change=lambda: catalog.refresh())
catalog()
ui.run()