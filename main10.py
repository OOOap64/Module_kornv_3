from nicegui import ui

cls=[
    {"name":"ID", "label":"ID", "field":"ID"},
    {"name":"Name", "label":"Name", "field":"Name"},
    {"name":"Price", "label":"Price", "field":"Price"},
]
rws=[

]
pending={}
def next_id()->int:
    if tbl.rows==[]:
        return 1
    return max(r["ID"] for r in tbl.rows)+1

def update_contr()->None:
    cnt_lb.set_text(f"Amount of objects: {len(tbl.rows)}")

def add_book()->None:
    name=(titl_i.value or '').strip()
    prc=(prc_i.value or '').strip()
    if not name:
        ui.notify("Name shouldn't be empty")
        return 
    tbl.add_row({
        "ID":next_id(),
        "Name":name,
        "Price":prc
    }) 
    titl_i.value=""
    prc_i.value=""
    update_contr()
    ui.notify("The new bject is added")

def render_del_info()->None:
    bk=pending["book"]
    info_box.clear()
    with info_box:
        ui.label("Delete it")
        for lb, vl in (
            ("ID", bk["ID"]),
            ("Name", bk["Name"]),
            ("Price", bk["Price"]),
        ):
            with ui.row():
                ui.label(f'{lb} :')
                ui.label(f'{vl} ;')


def open_del_dial()->None:
    if not tbl.selected:
        ui.notify("First, you should choose", type="warning")
        return 
    pending["book"]=tbl.selected[0]
    render_del_info()
    dialog.open()

def del_obj():
    bk=pending["book"]
    if bk is None:
        dialog.close()
        return 
    tbl.remove_rows([bk])
    update_contr()

ui.page_title("Objects")

with ui.column():
    ui.label("Objects")
    with ui.card():
        ui.label("ADD")
        with ui.row():
            titl_i=ui.input()
            prc_i=ui.input()
            ui.button("Add", on_click=add_book)
    tbl=ui.table(
        columns=cls, rows=rws, row_key='ID', selection='single'
    )
    with ui.row():
        cnt_lb=ui.label()
        ui.button("Remove", on_click=open_del_dial)
with ui.dialog() as dialog, ui.card():
    info_box=ui.column()
    with ui.row():
        ui.button("Cancel", on_click=dialog.close)
        ui.button("Delete", on_click=del_obj)

update_contr()

ui.run(title="Objects")