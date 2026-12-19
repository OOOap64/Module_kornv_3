from nicegui import ui

name=ui.input("Name")
prc=ui.number("Price", value=100, min=0)
quantity=ui.number("Quantity", value=10, min=0)
discount=ui.number("Discount", value=10, min=0)
res=ui.label("Reslut: 0 руб")
def cal():
    tot=int(prc.value or 0)  *(quantity.value or 0) 
    ds=(tot or 0)*(discount.value or 0)//100
    res.set_text(f"Reslut: {int(tot-ds)} руб")

ui.button("Compute", on_click=cal)
ui.run()