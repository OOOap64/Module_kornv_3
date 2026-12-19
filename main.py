# from nicegui import ui

# books = [
#     {'id': 1, 'title': 'Война и мир', 'author': 'Лев Толстой', 'year': 1869, 'genre': 'Роман-эпопея'},
#     {'id': 2, 'title': 'Преступление и наказание', 'author': 'Фёдор Достоевский', 'year': 1866, 'genre': 'Роман'},
#     {'id': 3, 'title': 'Мастер и Маргарита', 'author': 'Михаил Булгаков', 'year': 1967, 'genre': 'Роман'},
# ]

# columns = [
#     {'name': 'id', 'label': 'ID', 'field': 'id', 'align': 'left'},
#     {'name': 'title', 'label': 'Название', 'field': 'title', 'align': 'left', 'sortable': True},
#     {'name': 'author', 'label': 'Автор', 'field': 'author', 'align': 'left', 'sortable': True},
#     {'name': 'year', 'label': 'Год', 'field': 'year', 'align': 'center', 'sortable': True},
#     {'name': 'genre', 'label': 'Жанр', 'field': 'genre', 'align': 'left', 'sortable': True},
# ]

# pending: dict = {}


# def next_id() -> int:
#     return max((row['id'] for row in table.rows), default=0) + 1


# def update_counter() -> None:
#     count_label.set_text(f'Всего книг: {len(table.rows)}')

# def add_book() -> None:
#     title = (title_input.value or '').strip()
#     author = (author_input.value or '').strip()
#     genre = (genre_input.value or '').strip()
#     year = year_input.value

#     if not title or not author:
#         ui.notify('Заполните хотя бы название и автора', type='warning')
#         return

#     table.add_row({
#         'id': next_id(),
#         'title': title,
#         'author': author,
#         'year': int(year) if year is not None else '—',
#         'genre': genre or '—',
#     })
#     title_input.value = ''
#     author_input.value = ''
#     year_input.value = None
#     genre_input.value = ''
#     update_counter()
#     ui.notify(f'Книга «{title}» добавлена', type='positive')


# def open_delete_dialog() -> None:
#     if not table.selected:
#         ui.notify('Сначала выделите книгу в таблице', type='warning')
#         return
#     pending['book'] = table.selected[0]
#     render_delete_info()
#     dialog.open()


# def render_delete_info() -> None:
#     book = pending['book']
#     info_box.clear()
#     with info_box:
#         ui.label('Вы действительно хотите удалить эту книгу?') \
#             .classes('text-lg font-semibold')
#         for label, value in (
#             ('ID', book['id']),
#             ('Название', book['title']),
#             ('Автор', book['author']),
#             ('Год', book['year']),
#             ('Жанр', book['genre']),
#         ):
#             with ui.row().classes('w-full justify-between gap-6'):
#                 ui.label(f'{label}:').classes('text-gray-500')
#                 ui.label(str(value)).classes('font-medium text-right')


# def delete_book() -> None:
#     book = pending.pop('book', None)
#     if book is None:
#         dialog.close()
#         return
#     table.remove_rows([book])
#     update_counter()
#     dialog.close()
#     ui.notify(f'Книга «{book["title"]}» удалена', type='negative')


# ui.page_title('Библиотека')

# with ui.column().classes('w-full max-w-5xl mx-auto p-6 gap-6'):
#     ui.label('Библиотека').classes('text-3xl font-bold')

#     with ui.card().classes('w-full'):
#         ui.label('Добавить книгу').classes('text-xl font-semibold')
#         with ui.row().classes('w-full items-end gap-4'):
#             title_input = ui.input('Название').classes('flex-1 min-w-[180px]')
#             author_input = ui.input('Автор').classes('flex-1 min-w-[180px]')
#             year_input = ui.number('Год', min=0, max=2100, precision=0).classes('w-28')
#             genre_input = ui.input('Жанр').classes('flex-1 min-w-[150px]')
#             ui.button('Добавить', on_click=add_book, color='primary').props('icon=add')

#     table = ui.table(
#         columns=columns, rows=books, row_key='id', selection='single',
#     ).classes('w-full')

#     with ui.row().classes('w-full items-center justify-between'):
#         count_label = ui.label()
#         ui.button('Удалить выбранное', on_click=open_delete_dialog, color='negative') \
#             .props('icon=delete')

# with ui.dialog() as dialog, ui.card().classes('gap-4 w-96'):
#     info_box = ui.column().classes('w-full gap-2')
#     with ui.row().classes('w-full justify-end gap-2'):
#         ui.button('Отмена', on_click=dialog.close).props('flat')
#         ui.button('Удалить', on_click=delete_book, color='negative')

# update_counter()

# ui.run(title='Библиотека')


from pymongo import MongoClient 
from nicegui import ui
clnt=MongoClient("mongodb://localhost:27017/")
us_db=clnt["users"]#.insert_many(clints)


@ui.page("/")
def index():
    ui.link("Register", "/reg")
    ui.link("Enter", "/")
    nm=ui.input("Username")
    ps=ui.input("Password")
    chk=ui.label("")
    def check():
        us=us_db["users"].find({"name":nm.value})
        if us["password"]==ps:
            ui.notify("You entered successfully", type="positive")
            return 
        ui.notify("You printed wrong", type="negative")
    ui.button("Ready", on_click=check)

@ui.page("/reg")
def index():
    ui.link("Register", "/reg")
    ui.link("Enter", "/")
    nm1=ui.input("Username")
    ps1=ui.input("Password")

    def add():
        us1=us_db["users"].find({"name":nm1.value})
        if us1["password"]==us1:
                ui.notify("Such user exists, print a uniq name. ", type="warning")
                return 
        us_db["users"].insert_one({"name":nm1.value, "password":ps1.value})
    ui.button("Ready", on_click=add)

ui.run()