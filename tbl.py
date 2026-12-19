from nicegui import ui

cls=[
    {"name":"ID", "label":"ID", "field":"ID"},
    {"name":"Name", "label":"Name", "field":"Name"},
    {"name":"Price", "label":"Price", "field":"Price"},
    {"name":"link", "label":"Image", "field":"link"},
]
rws=[
    {"ID":1, "Name":"AAA", "Price":323, "link":"http://127.0.0.1:8080/img/1", "Path":"static/images/books_novel.svg"},
    {"ID":2, "Name":"AAA", "Price":323, "link":"http://127.0.0.1:8080/img/2", "Path":"static/images/books_python.svg"},
    {"ID":3, "Name":"AAA", "Price":323, "link":"http://127.0.0.1:8080/img/3", "Path":"static/images/books_habits.svg"},
]

@ui.page("/")
def main():
    tbl=ui.table(columns=cls, rows=rws, selection="single")
    def red():
        obj=tbl.selected[0]
        ui.navigate.to(f"/img/{obj["ID"]}")
    ui.button("Image", on_click=red)

@ui.page("/img/{id}")
def img(id:int):
    obj=None
    for i in rws:
        if i["ID"]==id:
            obj=i
            break
    ui.link("BACK", "/")
    ui.image(obj["Path"]) 


ui.run()