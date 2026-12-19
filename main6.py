from nicegui import ui

def cal():
    tot=(prc.value or 0) * (qnt.value or 0)
    ds=(tot*discont.value)//100
    res.set_text(f"Result: {tot-ds}")

prc=ui.number("Price", on_change=cal)
qnt=ui.number("Quantity", on_change=cal)
discont=ui.number("Discount", on_change=cal)
res=ui.label("Result: 0 ")
ui.run()