from nicegui import ui

rws=[
    {"id":1, "name":"PC", "category":"Device", "price":120},
    {"id":2, "name":"Printer", "category":"Device", "price":120},
    {"id":3, "name":"Mouse", "category":"Device", "price":120},
    {"id":4, "name":"Phone", "category":"Device", "price":120},
    {"id":5, "name":"TV", "category":"Device", "price":120},
    {"id":6, "name":"Drill", "category":"Tool", "price":120},
    {"id":7, "name":"Hammer", "category":"Tool", "price":10},
    {"id":8, "name":"Saw", "category":"Tool", "price":12},
    {"id":9, "name":"Wrench", "category":"Tool", "price":120},
    {"id":10, "name":"Plank", "category":"Building material", "price":120},
]
cls=[
    {"name":"id", "label":"ID", "field":"id", "sortable":True},
    {"name":"name", "label":"name", "field":"name", "sortable":True},
    {"name":"category", "label":"category", "field":"category", "sortable":True},
    {"name":"price", "label":"price", "field":"price", "sortable":True},
]
tb=ui.table(columns=cls, rows=rws, row_key="price")
ui.run()