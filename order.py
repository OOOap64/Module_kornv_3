from nicegui import ui

rw=[
    {"ID":1, "Name":"A"},
    {"ID":2, "Name":"B"},
    {"ID":3, "Name":"C"},
    {"ID":4, "Name":"D"},
]
cls=[
    {"name":"ID", "label":"ID", "field":"ID"},
    {"name":"Name", "label":"Name", "field":"Name"},
]
# tbl=ui.table(columns=cls, rows=rw, selection='single')
# @ui.refreshable
def crt_tbl():

    for cl in cls:
        with ui.column():
            ky=cl["name"]
            ui.label(ky)
            for r in rw:
                ui.label(r[ky])
@ui.refreshable
def ordr():
    d=rw
    ky=slc.value
    for i in range(len(d)):
        for ii in  range(i):
            if d[ii+1][ky]>d[ii][ky]:
                d[ii+1], d[ii]=d[ii], d[ii+1]
    if desc.value:
        d=reversed(d)
    print(f"\n\n{[i for i in d]}\n\n")
    # tbl.update_rows([i for i in d])
    rw=d 
    crt_tbl()
slc=ui.select(["ID", "Name"], value="ID")

desc=ui.checkbox()
ui.button("Ready", on_click=lambda:ordr.refresh())
# f=lambda :crt_tbl.refresh
# f()
crt_tbl()
ui.run()