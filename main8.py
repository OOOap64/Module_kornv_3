from nicegui import ui

rws=[
    {"id":1, "name":"PC", "category":"Device", "price":120},
    {"id":2, "name":"Printer", "category":"Device", "price":120},
    {"id":3, "name":"Mouse", "category":"Device", "price":120},
    {"id":4, "name":"Phone", "category":"Device", "price":120},
    {"id":5, "name":"TV", "category":"Device", "price":120},
    {"id":6, "name":"Drill", "category":"Tool", "price":120},
    {"id":7, "name":"Hammer", "category":"Tool", "price":120},
    {"id":8, "name":"Saw", "category":"Tool", "price":120},
    {"id":9, "name":"Wrench", "category":"Tool", "price":120},
    {"id":10, "name":"Plank", "category":"Building material", "price":120},
]
cls=[
    {"name":"id", "label":"ID", "field":"id"},
    {"name":"name", "label":"name", "field":"name"},
    {"name":"category", "label":"category", "field":"category"},
    {"name":"price", "label":"price", "field":"price"},
]
ky="id"
d=False
ui.label("By descending")
desc_ch=ui.checkbox()
slcd=ui.select([
    "id",
"name",
"category",
"price",
], value="id")
def sort():
    global rws
    rws=sorted(list(rws), key=lambda a:a[ky], reverse=d)
    return rws

@ui.refreshable
def search():
    tb.clear()
    m=[]
    for i in rws:
        if inp.value in i["name"]:
            m.append(i)
    tb.update_rows(m)


ui.button("sort", on_click=sort)
tb=ui.table(columns=cls, rows=(sort() or rws))
def on_sort(e):
    global ky 
    ky=e.value
    tb.rows=sort()
    tb.update()
def on_dsort(e):
    global d
    d=e.value
    tb.rows=sort()
    tb.update()
slcd.on_value_change(on_sort)
desc_ch.on_value_change(on_dsort)
inp=ui.input("Search", on_change=lambda:search.refresh())
ui.run()