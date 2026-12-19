import sqlite3 
import pandas as pd 
from nicegui import ui 
sortt=""

def load():
    with sqlite3.connect('database.db') as db:
        cur=db.cursor()
        db.commit()
        return pd.read_sql_query(f'SELECT * FROM toys {sortt}; ', db)
@ui.refreshable
def sort():
    sortt=f"ORDER BY {slcd.value}"
    if desc:
        sortt+=" DESC"
    tbl=ui.table.from_pandas(load(), pagination=10)
    ui.input('Search').bind_value(tbl, 'filter')
desc=ui.checkbox()
slcd=ui.select(["id", "name", "prc"], value="id")
ui.button("Sort", on_click=lambda : sort.refresh())
sort()

ui.run()