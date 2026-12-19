from nicegui import ui

# Простые данные
products = [
    {"name": "Ноутбук", "price": 89990},
    {"name": "Смартфон", "price": 54990},
    {"name": "Наушники", "price": 12990},
    {"name": "Часы", "price": 15990},
    {"name": "Футболка", "price": 1490},
]

sort_mode = "name"  # name | price_asc | price_desc


def get_sorted_products():
    items = list(products)
    if sort_mode == "name":
        items.sort(key=lambda x: x["name"].lower())
    elif sort_mode == "price_asc":
        items.sort(key=lambda x: x["price"])
    elif sort_mode == "price_desc":
        items.sort(key=lambda x: x["price"], reverse=True)
    return items


@ui.page("/")
def main_page():
    ui.label("Простая сортировка (NiceGUI)").classes("text-2xl font-bold mb-4")

    sort_select = ui.select(
        {
            "name": "По названию (А–Я)",
            "price_asc": "Цена: по возрастанию",
            "price_desc": "Цена: по убыванию",
        },
        value="name",
        label="Сортировка",
    ).classes("w-64 mb-4")

    table = ui.table(
        columns=[
            {"name": "name", "label": "Название", "field": "name", "align": "left"},
            {"name": "price", "label": "Цена (₽)", "field": "price", "align": "right"},
        ],
        rows=get_sorted_products(),
        row_key="name",
    ).classes("w-full max-w-xl")

    def on_sort_change(e):
        global sort_mode
        sort_mode = e.value
        table.rows = get_sorted_products()
        table.update()

    sort_select.on_value_change(on_sort_change)

    ui.separator().classes("my-4")
    ui.label("Запуск: python sort_app.py").classes("text-gray-500")


if __name__ in {"__main__", "__mp_main__"}:
    ui.run(title="Простая сортировка", port=8081)