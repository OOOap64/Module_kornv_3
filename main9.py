from nicegui import ui

prods=[]
nm=ui.input("Name")
prc=ui.number("Price", min=0)
qnt=ui.number("Quantity", min=0)
cat=ui.input("Category")
cls=[
    {"name":"Id", "label":"Id", "field":"Id"},
    {"name":"Name", "label":"Name", "field":"Name"},
    {"name":"Price", "label":"Price", "field":"Price"},
    {"name":"Quantity", "label":"Quantity", "field":"Quantity"},
    {"name":"Category", "label":"Category", "field":"Category"},

]
def add():
    if None is [nm.value, prc.value, cat.value,  qnt.value]:
        ui.nofity("Unfortunally, all fields must be filled")
        return
    prods.append({"Id":len(prods), 
                  "Name":nm.value, 
                  "Price":prc.value, 
                  "Quantity":qnt.value,
                  "Category":cat.value
                  })
    tbl.rows=prods
ui.button("Add", on_click=add)
tbl=ui.table(columns=cls, rows=prods, row_key='Id')
ui.run()