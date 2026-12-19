# # from nicegui import ui 

# # with ui.column():
# #     ui.label("Panel of control")
# #     with ui.row():
# #         ui.button("Add")
# #         ui.button("Edit")
# #         ui.button("Delete", color="red")

# # with ui.row():
# #     with ui.column():
# #         ui.label("1")
# #         ui.label("1")
# #         ui.label("1")
# #     with ui.column():
# #         ui.label("2")
# #         ui.label("2")
# #         ui.label("2")

# # ui.run()
# from pymongo import MongoClient 
# from nicegui import ui
# clnt=MongoClient("mongodb://localhost:27017/")

# clints=[
#     {"name":"User", "password":"User"},
#     {"name":"User1", "password":"User1"},
# ]
# us_db=clnt["users"]["users"].insert_many(clints)

# def check():
#     us=us_db.findOne({"name":nm.value})
#     if us["password"]==ps:
#         chk.set_text("You entered successful")
#         return 
#     chk.set_text("You printed wrong")
# def add():
#     us1=us_db.findOne({"name":nm1.value})
#     if us["password"]==us1:
#             chk.set_text("Such user exists, print a uniq name. ")
#             return 
#     us_db.insert_one({"name":nm1.value, "password":ps1.value})

# @ui.page("/")
# def index():
#     ui.link("Register", "/reg")
#     ui.link("Enter", "/")
#     nm=ui.input("Username")
#     ps=ui.input("Password")
#     chk=ui.label("")
#     ui.button("Ready", on_click=check)

# @ui.page("/reg")
# def index():
#     ui.link("Register", "/reg")
#     ui.link("Enter", "/")
#     nm1=ui.input("Username")
#     ps1=ui.input("Password")
#     chk=ui.label("")
#     ui.button("Ready", on_click=check)

# ui.run()
from nicegui import ui
prods=[
    {'name':'Cow', 'price':1232, 'amount':7, 'path':"cow1.png"},
    {'name':'Cube', 'price':400, 'amount':100, 'path':"cube.png"},
    {'name':'estik_of_program_store.png', 'amount':3, 'price':400, 'path':"estik_of_program_store.png"},
    {'name':'login', 'amount':6, 'price':400, 'path':"login.png"},
    {'name':'Shop', 'amount':6, 'price':60, 'path':"shop1_good.png"},
    {'name':'Vigor', 'amount':6, 'price':60, 'path':"vigor.jpd"},
]
with ui.row():
    for pd in prods:
        with ui.card():
            ui.label(pd['name'])
            ui.label(f'{pd['price']}')
            ui.image(f"{pd['amount']}")
            ui.image(pd['path'])

ui.run()