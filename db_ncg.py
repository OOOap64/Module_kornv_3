import psycopg2 as psy
from nicegui import ui 
conn=psy.connect(
        database="DataBase_1",
        password="U1",
        user="U1",
        host="localhost",
        port="5433",
)
@ui.refreshable
def tbl_change():
        tbl_nm=tbl_nm.value
tbl_nm=ui.select([
    "Goods",
    "Role",
    "Size",
    "users",
    "Image",
], value="Role", on_change=tbl_change.refresh)
fields={}
vars=[]
cls=[]
# @ui.refreshable
def get_input():
    for k, v in fields.items():
        ui.label(f"{k} {v.value}")
@ui.refreshable
def cls_typ():
    with conn.cursor() as cur:
        cur.execute(f"SELECT * FROM \"{str(tbl_nm.value)}\"")
        cls=[(d[0], i) for d, i in zip(cur.description, range(len(cur.description)))]
        vars=cur.fetchall()
        tps=[type(v) for v in vars]
        with ui.row():
            for tp, cl in zip(tps, cls):
                with ui.column():
                    ui.label(cl[0].capitalize())
                    if cl[0]=="path":
                        fields[cl[0]]=ui.input(label=cl[0].capitalize())
                        for rw in vars:
                            ui.image(rw[cl[1]]).style("width: 100px; height: 100px; border: 2px solid black;")
                        continue 
                    if tp==int:
                        fields[cl[0]]=ui.number(label=cl[0].capitalize())
                        for rw in vars:
                            ui.label(rw[cl[1]]).style("width: 100px; height: 100px;")
                        continue 

                    fields[cl[0]]=ui.input(label=cl[0].capitalize()) 
                    for rw in vars:
                        ui.label(rw[cl[1]]).style("width: 100px; height: 100px;")
                                        
            ui.button("Reday", on_click=get_input)
            ui.button("rename the table", on_click=tbl_change)
            ui.button("Table change", on_click=cls_typ.refresh)
cls_typ()

ui.run()