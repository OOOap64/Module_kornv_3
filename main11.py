from nicegui import ui
prods=[
    {'name':'Cow', 'price':1232, 'amount':7, 'path':"images\\1.webp"},
    {'name':'Cube', 'price':400, 'amount':100, 'path':"images\\2.webp"},
    {'name':'estik_of_program_store.png', 'amount':3, 'price':400, 'path':"images\\3.webp"},
    {'name':'login', 'amount':6, 'price':400, 'path':"images\\4.webp"},
    {'name':'Shop', 'amount':6, 'price':60, 'path':"images\\5.webp"},
    {'name':'Vigor', 'amount':6, 'price':60, 'path':"images\\6.webp"},
]
with ui.row():
    for pd in prods:
        with ui.card():
            ui.label(pd['name'])
            ui.label(f'{pd['price']}')
            ui.label(f"{pd['amount']}")
            ui.image(pd['path'])

ui.run()