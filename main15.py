
from nicegui import ui
import copy 
cls=[
    {"name":"ID", "label":"ID", "field":"ID"},
    {"name":"Name", "label":"Name", "field":"Name"},
    {"name":"Category", "label":"Category", "field":"Category"},
    {"name":"Price", "label":"Price", "field":"Price"},
    {"name":"Path", "label":"Path", "field":"Path"},
]
tbl=None
rws=[

{"ID":1,"Name":"Магазин электроники", "Category":"", "Price":12, "Path":"image\\/1.webp"},
{"ID":2,"Name":"Магазин мебели", "Category":"", "Price":12, "Path":"image\\/2.webp"},
{"ID":3,"Name":"Книжный магазин", "Category":"", "Price":12, "Path":"image\\/3.webp"},
{"ID":4,"Name":"Прокат автомобилей", "Category":"", "Price":12, "Path":"image\\/4.webp"},
{"ID":5,"Name":"Магазин одежды", "Category":"", "Price":12, "Path":"image\\/5.webp"},
{"ID":6,"Name":"Библиотека", "Category":"", "Price":12, "Path":"image\\/6.webp"},
{"ID":7,"Name":"Магазин спортивных товаров", "Category":"", "Price":12, "Path":"image\\/7.webp"},
{"ID":8,"Name":"Склад оборудования", "Category":"", "Price":12, "Path":"image\\/8.webp"},
{"ID":9,"Name":"Магазин автозапчастей", "Category":"", "Price":12, "Path":"image\\/9.webp"},
{"ID":10,"Name":"Туристическое агентство", "Category":"", "Price":12, "Path":"images\\10.webp"},
{"ID":11,"Name":"Цветочный магазин", "Category":"", "Price":12, "Path":"images\\11.webp"},
{"ID":12,"Name":"Магазин бытовой техники", "Category":"", "Price":12, "Path":"images\\12.webp"},
{"ID":13,"Name":"Прокат инструментов", "Category":"", "Price":12, "Path":"images\\13.webp"},
{"ID":14,"Name":"Магазин строительных материалов", "Category":"", "Price":12, "Path":"images\\14.webp"},
{"ID":15,"Name":"Зоомагазин", "Category":"", "Price":12, "Path":"images\\15.webp"},
]
def css():
    ui.add_css("""
        a{
            color:lime;
            text-decoration: none;
        }
        .wind{
            background: black;
            color: lime;
        }
        .addd{
            background: #aaa;
            color: lime;
        }
    """)
def next_id():
    if rws ==[]:
        return 1
    return max([i["ID"] for i in rws])+1
@ui.page("/img/{id}")
def img(id:int):
    css()
    obj=None
    for i in rws:
        if i["ID"]==id:
            obj=i
            break
    with ui.card().classes("wind"):
        ui.link("BACK", "/")
        ui.image(obj["Path"]).style("width: 500px; height: 500px;")

@ui.page("/about")
def ad():
    css()
    with ui.card().classes("wind"):
        ui.link("BACK", "/")
        ui.label("✏️✏️✏️✏️")
         
@ui.page("/")
def main():
    css()
    def delt():
        rws.remove(tbl.selected[0])
        tbl.remove_row(tbl.selected[0])
        summ()
        dialg.close()
    def inf_del():
        # if tbl.rows is None:
        #     ui.notify("No rows for deleting", type="negative")
        #     return 
        slcd=tbl.selected[0]
        lbl.set_text(f"Name: {slcd["Name"]}\nCategory: {slcd["Category"]}\nPrice: {slcd["Price"]}\\Path: {slcd["Path"]}")
    def dia_del():
        if tbl is None:
            ui.notify("No rows for deleting", type="negative")
            return 
        if tbl.selected:
            dialg.open()
            inf_del()
            return 
        ui.notify("No selected objects for deleting", type="warning")
    
    def summ():
        if tbl.rows==[] or tbl.row is None:
            sum_lb.set_text( f"Sum of Price:{0}")
        sum_lb.set_text(f"Sum of Price:{sum([i["Price"] for i in tbl.rows])}")
        
    # @ui.refreshable
    def edit():
        m=[
            ed_nm.value,
            ed_prc.value,
            ed_ct.value,
            ed_pth.value
        ]
        if "" in m or  0 in m:
            ui.notify("No empty change", type="warning")
            return
        else:
            if rws == []:
                ui.notify("No rows cahnge", type="warning")
                return
            sid=tbl.rows.index(tbl.selected[0])
            tbl.rows[sid]["Name"]=str(ed_nm.value)
            tbl.rows[sid]["Price"]=float(ed_prc.value)
            tbl.rows[sid]["Category"]=str(ed_ct.value)
            tbl.rows[sid]["Path"]=str(ed_pth.value)
            rws[sid]={
                "ID":tbl.rows[sid]["ID"],
                "Name":str(ed_nm.value),
                "Price":float(ed_prc.value),
                "Category":str(ed_ct.value),
                "Path":str(ed_pth.value)
            }

        tbl.rows=rws 
        tbl.update()
        edt_dlg.close()        
    def edr_open():
        if rws is not []:
            if tbl.selected:
                edt_dlg.open()
                return
        ui.notify("Before editing you should select a object", type="warning")

    with ui.card().classes("wind"):
        with ui.row():
            ui.link("About", "/about")
        with ui.row():
            with ui.card().classes("addd"):
                def add():
                    tbl.add_row({
                    "ID":next_id(),
                    "Name":nm_f.value,
                    "Category":ct_f.value,
                    "Price":prc_f.value,
                    "Path":pth_f.value,
                    })
                    rws.append(
                        {
                    "ID":next_id(),
                    "Name":nm_f.value,
                    "Category":ct_f.value,
                    "Price":prc_f.value,
                    "Path":pth_f.value,
                    }
                    )
                    summ()
                nm_f=ui.input(label="Name")
                ct_f=ui.select(["A", "B", "C"], label="Category")
                prc_f=ui.number(label="Price")
                pth_f=ui.input(label="Path")
                ui.button("Add", on_click=add, color="grey")
            with ui.card().classes("addd"):
                def red_img():
                    if tbl.selected is None:
                        ui.notify("Not selcted row to look its image", type="warning")
                        return
                    obj=tbl.selected[0]
                    ui.navigate.to(f"/img/{obj["ID"]}")
                ui.button("Image", on_click=red_img, color="grey")
                with ui.dialog() as edt_dlg:
                    with ui.card():
                        ed_nm=ui.input(label="Name")
                        ed_ct=ui.input(label="Category")
                        ed_prc=ui.number(label="Price")
                        ed_pth=ui.input(label="Path")
                        ui.button("Cancel", on_click=edt_dlg.close)
                        ui.button("Edit", on_click=edit)
                ui.button("Edit", on_click=edr_open, color="grey")
                with ui.dialog() as dialg:
                    with ui.card():
                        lbl=ui.label("Nothing")
                        ui.button("Cancel", on_click=dialg.close())
                        ui.button("Delete", on_click=delt )
                ui.button("Delete", on_click=dia_del, color="grey")
    with ui.card().classes("wind"):
        with ui.row():
            with ui.card().classes("addd"):
                slcd=ui.select([
                    "ID",
                    "Name",
                    "Price",
                    "Category",
                    "Path"
                ], value="ID")
                ui.label("Descending")
                desc=ui.checkbox()
            
            def sort_prds(ky=None):
                d=list(rws)
                if ky is None:
                    ky=slcd.value
                ky=str(ky)
                def sort_key(row):
                    value=row.get(ky)
                    if value is None:
                        return (2, "")
                    if isinstance(value, (int, float)):
                        return (0, float(value))
                    return (1, str(value))
                d.sort(key=sort_key, reverse=desc.value)
                return d
            with ui.card().classes("addd").style("overflow: scroll; width: 500px; height: 500px;"):
                tbl=ui.table(rows=sort_prds(), columns=cls, selection="single", row_key="ID").classes("lf")
            def on_sort_change(e=None):
                 if tbl is not None:
                    tbl.rows=sort_prds()
                    tbl.update()
            slcd.on_value_change(on_sort_change)
            desc.on_value_change(on_sort_change)

            sum_lb=ui.label("0")
            with ui.card().classes("addd"):
                ui.label("Search")
                nam=ui.input(label="Name").bind_value(tbl, 'filter')   
ui.run()