"""Nova Store — учебный каталог товаров на NiceGUI.

Запуск:
    python app.py

Приложение хранит данные в catalog_data.json, а изображения генерирует
в каталоге static/images при первом запуске.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from nicegui import app, ui

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / 'static'
IMAGES_DIR = STATIC_DIR / 'images'
DATA_FILE = BASE_DIR / 'catalog_data.json'

ALL_CATEGORIES = 'Все категории'
CATEGORIES = ['Электроника', 'Одежда', 'Книги']

CATEGORY_META: dict[str, dict[str, str]] = {
    'Электроника': {
        'icon': 'devices',
        'color': '#4f46e5',
        'soft': '#eef2ff',
        'description': 'Гаджеты и техника для работы, учёбы и отдыха',
    },
    'Одежда': {
        'icon': 'checkroom',
        'color': '#ea580c',
        'soft': '#fff7ed',
        'description': 'Базовая одежда, обувь и аксессуары на каждый день',
    },
    'Книги': {
        'icon': 'menu_book',
        'color': '#0f766e',
        'soft': '#ecfdf5',
        'description': 'Бестселлеры и профессиональная литература',
    },
}

SORT_OPTIONS = {
    'name': 'По названию (А–Я)',
    'price_asc': 'Цена: по возрастанию',
    'price_desc': 'Цена: по убыванию',
    'quantity_desc': 'Количество: по убыванию',
    'total_desc': 'Стоимость партии: по убыванию',
}

# ---------------------------------------------------------------------------
# Изображения товаров (SVG-иллюстрации, чтобы каталог работал без интернета)
# ---------------------------------------------------------------------------

ICON_SHAPES = {
    'laptop': '''
        <rect x="175" y="120" width="250" height="165" rx="16" fill="#ffffff" opacity="0.96"/>
        <rect x="195" y="140" width="210" height="125" rx="8" fill="#0f172a" opacity="0.16"/>
        <rect x="130" y="292" width="340" height="20" rx="10" fill="#ffffff" opacity="0.82"/>
        <rect x="155" y="298" width="290" height="6" rx="3" fill="#0f172a" opacity="0.12"/>
    ''',
    'phone': '''
        <rect x="243" y="92" width="114" height="216" rx="26" fill="#ffffff" opacity="0.96"/>
        <rect x="257" y="114" width="86" height="150" rx="12" fill="#0f172a" opacity="0.16"/>
        <circle cx="300" cy="284" r="8" fill="#0f172a" opacity="0.18"/>
        <rect x="280" y="100" width="40" height="6" rx="3" fill="#0f172a" opacity="0.12"/>
    ''',
    'headphones': '''
        <path d="M200 242 v-32 a100 100 0 0 1 200 0 v32" fill="none" stroke="#ffffff"
              stroke-width="22" stroke-linecap="round" opacity="0.95"/>
        <rect x="170" y="230" width="52" height="94" rx="24" fill="#ffffff" opacity="0.96"/>
        <rect x="378" y="230" width="52" height="94" rx="24" fill="#ffffff" opacity="0.96"/>
        <rect x="186" y="248" width="20" height="58" rx="10" fill="#0f172a" opacity="0.14"/>
        <rect x="394" y="248" width="20" height="58" rx="10" fill="#0f172a" opacity="0.14"/>
    ''',
    'watch': '''
        <rect x="252" y="70" width="96" height="52" rx="18" fill="#ffffff" opacity="0.6"/>
        <rect x="252" y="278" width="96" height="52" rx="18" fill="#ffffff" opacity="0.6"/>
        <rect x="238" y="112" width="124" height="176" rx="34" fill="#ffffff" opacity="0.96"/>
        <rect x="260" y="140" width="80" height="120" rx="18" fill="#0f172a" opacity="0.16"/>
        <path d="M300 168 v34 l22 14" fill="none" stroke="#0f172a" stroke-opacity="0.45"
              stroke-width="8" stroke-linecap="round"/>
        <circle cx="300" cy="202" r="5" fill="#0f172a" opacity="0.45"/>
    ''',
    'tshirt': '''
        <path d="M225 136 L283 106 Q300 126 317 106 L375 136 L350 184 L330 170 L330 298
                 L270 298 L270 170 L250 184 Z" fill="#ffffff" opacity="0.96"/>
        <path d="M282 108 Q300 138 318 108" fill="none" stroke="#0f172a" stroke-opacity="0.14"
              stroke-width="8" stroke-linecap="round"/>
    ''',
    'jacket': '''
        <path d="M228 134 L282 106 L300 122 L318 106 L372 134 L352 184 L336 170 L336 298
                 L264 298 L264 170 L248 184 Z" fill="#ffffff" opacity="0.96"/>
        <path d="M282 108 L300 152 L318 108" fill="none" stroke="#0f172a" stroke-opacity="0.16"
              stroke-width="8" stroke-linecap="round"/>
        <path d="M300 152 V298" stroke="#0f172a" stroke-opacity="0.18" stroke-width="5"/>
        <circle cx="312" cy="210" r="5" fill="#0f172a" opacity="0.25"/>
        <circle cx="312" cy="240" r="5" fill="#0f172a" opacity="0.25"/>
    ''',
    'sneaker': '''
        <path d="M165 268 Q170 214 220 206 L262 218 Q300 232 336 250 Q382 271 412 282
                 Q438 291 438 308 L438 320 L165 320 Z" fill="#ffffff" opacity="0.96"/>
        <path d="M214 226 L246 238 M200 246 L236 256 M222 266 L256 276" stroke="#0f172a"
              stroke-opacity="0.16" stroke-width="7" stroke-linecap="round"/>
        <rect x="158" y="316" width="286" height="18" rx="9" fill="#ffffff" opacity="0.7"/>
    ''',
    'hoodie': '''
        <path d="M270 126 Q300 80 330 126" fill="none" stroke="#ffffff" stroke-width="18"
              stroke-linecap="round" opacity="0.55"/>
        <path d="M230 138 L282 110 L318 110 L370 138 L352 184 L334 170 L334 298 L266 298
                 L266 170 L248 184 Z" fill="#ffffff" opacity="0.96"/>
        <path d="M282 112 Q300 140 318 112" fill="none" stroke="#0f172a" stroke-opacity="0.14"
              stroke-width="8" stroke-linecap="round"/>
        <path d="M284 178 V218 M316 178 V218" stroke="#0f172a" stroke-opacity="0.2"
              stroke-width="6" stroke-linecap="round"/>
        <path d="M278 262 H322" stroke="#0f172a" stroke-opacity="0.14" stroke-width="6"
              stroke-linecap="round"/>
    ''',
    'book_code': '''
        <g transform="rotate(-7 300 200)">
            <rect x="208" y="108" width="184" height="188" rx="14" fill="#ffffff" opacity="0.96"/>
            <rect x="208" y="108" width="28" height="188" rx="14" fill="#0f172a" opacity="0.13"/>
            <rect x="228" y="108" width="10" height="188" fill="#0f172a" opacity="0.06"/>
            <rect x="262" y="146" width="96" height="11" rx="5.5" fill="#0f172a" opacity="0.18"/>
            <rect x="262" y="172" width="64" height="11" rx="5.5" fill="#0f172a" opacity="0.12"/>
            <path d="M298 226 l-18 20 18 20 M334 226 l18 20 -18 20" fill="none"
                  stroke="#0f172a" stroke-opacity="0.3" stroke-width="8" stroke-linecap="round"
                  stroke-linejoin="round"/>
        </g>
    ''',
    'book_habits': '''
        <g transform="rotate(6 300 200)">
            <rect x="208" y="108" width="184" height="188" rx="14" fill="#ffffff" opacity="0.96"/>
            <rect x="208" y="108" width="28" height="188" rx="14" fill="#0f172a" opacity="0.13"/>
            <rect x="228" y="108" width="10" height="188" fill="#0f172a" opacity="0.06"/>
            <rect x="262" y="146" width="96" height="11" rx="5.5" fill="#0f172a" opacity="0.18"/>
            <rect x="262" y="172" width="64" height="11" rx="5.5" fill="#0f172a" opacity="0.12"/>
            <circle cx="315" cy="244" r="31" fill="none" stroke="#0f172a" stroke-opacity="0.24"
                    stroke-width="8"/>
            <path d="M300 244 l11 11 20-22" fill="none" stroke="#0f172a" stroke-opacity="0.3"
                  stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
        </g>
    ''',
    'book_novel': '''
        <g transform="rotate(-4 300 200)">
            <rect x="208" y="108" width="184" height="188" rx="14" fill="#ffffff" opacity="0.96"/>
            <rect x="208" y="108" width="28" height="188" rx="14" fill="#0f172a" opacity="0.13"/>
            <rect x="228" y="108" width="10" height="188" fill="#0f172a" opacity="0.06"/>
            <rect x="262" y="146" width="96" height="11" rx="5.5" fill="#0f172a" opacity="0.18"/>
            <rect x="262" y="172" width="64" height="11" rx="5.5" fill="#0f172a" opacity="0.12"/>
            <path d="M315 214 l9 20 22 2 -17 14 5 22 -19-11 -19 11 5-22 -17-14 22-2 Z"
                  fill="#0f172a" opacity="0.24"/>
        </g>
    ''',
    'book_python': '''
        <g transform="rotate(5 300 200)">
            <rect x="208" y="108" width="184" height="188" rx="14" fill="#ffffff" opacity="0.96"/>
            <rect x="208" y="108" width="28" height="188" rx="14" fill="#0f172a" opacity="0.13"/>
            <rect x="228" y="108" width="10" height="188" fill="#0f172a" opacity="0.06"/>
            <rect x="262" y="146" width="96" height="11" rx="5.5" fill="#0f172a" opacity="0.18"/>
            <rect x="262" y="172" width="64" height="11" rx="5.5" fill="#0f172a" opacity="0.12"/>
            <text x="315" y="260" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif"
                  font-size="54" font-weight="700" fill="#0f172a" opacity="0.26">Py</text>
        </g>
    ''',
}

IMAGE_SPECS: dict[str, dict[str, str]] = {
    'electronics_laptop.svg': {'c1': '#4338ca', 'c2': '#06b6d4', 'icon': 'laptop'},
    'electronics_phone.svg': {'c1': '#6d28d9', 'c2': '#ec4899', 'icon': 'phone'},
    'electronics_headphones.svg': {'c1': '#0369a1', 'c2': '#6366f1', 'icon': 'headphones'},
    'electronics_watch.svg': {'c1': '#0f766e', 'c2': '#22c55e', 'icon': 'watch'},
    'clothing_tshirt.svg': {'c1': '#ea580c', 'c2': '#ef4444', 'icon': 'tshirt'},
    'clothing_jacket.svg': {'c1': '#334155', 'c2': '#0ea5e9', 'icon': 'jacket'},
    'clothing_sneaker.svg': {'c1': '#e11d48', 'c2': '#f59e0b', 'icon': 'sneaker'},
    'clothing_hoodie.svg': {'c1': '#7c3aed', 'c2': '#ec4899', 'icon': 'hoodie'},
    'books_code.svg': {'c1': '#0f766e', 'c2': '#14b8a6', 'icon': 'book_code'},
    'books_habits.svg': {'c1': '#b45309', 'c2': '#f59e0b', 'icon': 'book_habits'},
    'books_novel.svg': {'c1': '#7e22ce', 'c2': '#a855f7', 'icon': 'book_novel'},
    'books_python.svg': {'c1': '#1d4ed8', 'c2': '#38bdf8', 'icon': 'book_python'},
}

CATEGORY_IMAGES = {
    'Электроника': [
        'electronics_laptop.svg',
        'electronics_phone.svg',
        'electronics_headphones.svg',
        'electronics_watch.svg',
    ],
    'Одежда': [
        'clothing_tshirt.svg',
        'clothing_jacket.svg',
        'clothing_sneaker.svg',
        'clothing_hoodie.svg',
    ],
    'Книги': [
        'books_code.svg',
        'books_habits.svg',
        'books_novel.svg',
        'books_python.svg',
    ],
}

SEED_PRODUCTS: list[dict[str, Any]] = [
    {
        'id': 1,
        'name': 'Ноутбук Aurora X14',
        'category': 'Электроника',
        'price': 89990,
        'quantity': 5,
        'description': 'Лёгкий 14-дюймовый ноутбук для работы, учёбы и задач с графикой.',
        'image': 'electronics_laptop.svg',
    },
    {
        'id': 2,
        'name': 'Смартфон Nova S',
        'category': 'Электроника',
        'price': 54990,
        'quantity': 8,
        'description': 'Смартфон с ярким AMOLED-экраном, быстрой зарядкой и камерой 50 Мп.',
        'image': 'electronics_phone.svg',
    },
    {
        'id': 3,
        'name': 'Наушники Pulse Air',
        'category': 'Электроника',
        'price': 12990,
        'quantity': 15,
        'description': 'Беспроводные наушники с активным шумоподавлением и до 30 часов работы.',
        'image': 'electronics_headphones.svg',
    },
    {
        'id': 4,
        'name': 'Умные часы TimeFit 2',
        'category': 'Электроника',
        'price': 15990,
        'quantity': 10,
        'description': 'Спортивные часы с пульсометром, GPS и защитой от воды.',
        'image': 'electronics_watch.svg',
    },
    {
        'id': 5,
        'name': 'Футболка Basic Cotton',
        'category': 'Одежда',
        'price': 1490,
        'quantity': 40,
        'description': 'Хлопковая футболка свободного кроя на каждый день.',
        'image': 'clothing_tshirt.svg',
    },
    {
        'id': 6,
        'name': 'Джинсовая куртка Denim Classic',
        'category': 'Одежда',
        'price': 4990,
        'quantity': 12,
        'description': 'Классическая джинсовая куртка из плотного хлопка.',
        'image': 'clothing_jacket.svg',
    },
    {
        'id': 7,
        'name': 'Кроссовки Runner Pro',
        'category': 'Одежда',
        'price': 6990,
        'quantity': 20,
        'description': 'Лёгкие беговые кроссовки с амортизирующей подошвой.',
        'image': 'clothing_sneaker.svg',
    },
    {
        'id': 8,
        'name': 'Худи Oversize Soft',
        'category': 'Одежда',
        'price': 3290,
        'quantity': 25,
        'description': 'Тёплое худи оверсайз с мягкой флисовой подкладкой.',
        'image': 'clothing_hoodie.svg',
    },
    {
        'id': 9,
        'name': '«Чистый код»',
        'category': 'Книги',
        'price': 1890,
        'quantity': 30,
        'description': 'Роберт Мартин. Практические приёмы написания поддерживаемого кода.',
        'image': 'books_code.svg',
    },
    {
        'id': 10,
        'name': '«Атомные привычки»',
        'category': 'Книги',
        'price': 1490,
        'quantity': 35,
        'description': 'Джеймс Клир. Простая система формирования полезных привычек.',
        'image': 'books_habits.svg',
    },
    {
        'id': 11,
        'name': '«Мастер и Маргарита»',
        'category': 'Книги',
        'price': 1290,
        'quantity': 22,
        'description': 'Михаил Булгаков. Одно из самых известных произведений русской литературы.',
        'image': 'books_novel.svg',
    },
    {
        'id': 12,
        'name': '«Python. К вершинам мастерства»',
        'category': 'Книги',
        'price': 2490,
        'quantity': 18,
        'description': 'Лучано Рамальо. Продвинутые техники программирования на Python.',
        'image': 'books_python.svg',
    },
]


def make_svg(c1: str, c2: str, icon: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="600" height="400" viewBox="0 0 600 400" role="img">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{c1}"/>
      <stop offset="1" stop-color="{c2}"/>
    </linearGradient>
  </defs>
  <rect width="600" height="400" fill="url(#bg)"/>
  <circle cx="70" cy="60" r="130" fill="#ffffff" opacity="0.09"/>
  <circle cx="560" cy="360" r="160" fill="#ffffff" opacity="0.08"/>
  <circle cx="500" cy="60" r="60" fill="#ffffff" opacity="0.06"/>
  {ICON_SHAPES[icon]}
</svg>
'''


def ensure_assets() -> None:
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    for filename, spec in IMAGE_SPECS.items():
        path = IMAGES_DIR / filename
        if not path.exists() or path.stat().st_size == 0:
            path.write_text(make_svg(**spec), encoding='utf-8')


ensure_assets()
app.add_static_files('/static', str(STATIC_DIR))


# ---------------------------------------------------------------------------
# Состояние и работа с данными
# ---------------------------------------------------------------------------


class AppState:
    def __init__(self) -> None:
        self.products: list[dict[str, Any]] = load_products()
        self.search = ''
        self.category = ALL_CATEGORIES
        self.sort = 'name'
        self.view = 'cards'
        self.pending_add = False


def load_products() -> list[dict[str, Any]]:
    if DATA_FILE.exists():
        try:
            data = json.loads(DATA_FILE.read_text(encoding='utf-8'))
            if isinstance(data, list) and data:
                return [dict(item) for item in data if isinstance(item, dict)]
        except (json.JSONDecodeError, OSError):
            pass
    seed = [dict(item) for item in SEED_PRODUCTS]
    write_products(seed)
    return seed


def write_products(products: list[dict[str, Any]]) -> None:
    DATA_FILE.write_text(
        json.dumps(products, ensure_ascii=False, indent=2),
        encoding='utf-8',
    )


def save_products() -> None:
    write_products(state.products)


def normalize_products() -> None:
    valid_ids: set[int] = set()
    next_id = 1
    for product in state.products:
        if product.get('category') not in CATEGORIES:
            product['category'] = CATEGORIES[0]
        product['name'] = str(product.get('name') or 'Без названия')
        product['description'] = str(product.get('description') or '')
        try:
            product['price'] = max(0.0, float(product.get('price', 0)))
        except (TypeError, ValueError):
            product['price'] = 0.0
        try:
            product['quantity'] = max(0, int(product.get('quantity', 0)))
        except (TypeError, ValueError):
            product['quantity'] = 0
        pool = CATEGORY_IMAGES[product['category']]
        if product.get('image') not in pool:
            product['image'] = pool[0]
        product_id = product.get('id')
        if not isinstance(product_id, int) or product_id in valid_ids:
            while next_id in valid_ids:
                next_id += 1
            product['id'] = next_id
        valid_ids.add(product['id'])
        next_id = max(next_id, product['id'] + 1)


state = AppState()
normalize_products()


# ---------------------------------------------------------------------------
# Вспомогательные функции
# ---------------------------------------------------------------------------


def money(value: float | int) -> str:
    value = float(value)
    if value.is_integer():
        return f'{int(value):,}'.replace(',', ' ') + ' ₽'
    return f'{value:,.2f}'.replace(',', ' ').replace('.', ',') + ' ₽'


def image_url(product: dict[str, Any]) -> str:
    return f'/static/images/{product["image"]}'


def pick_image(category: str) -> str:
    pool = CATEGORY_IMAGES[category]
    count = sum(1 for product in state.products if product['category'] == category)
    return pool[count % len(pool)]


def parse_price(raw: Any) -> float | None:
    try:
        value = float(raw)
    except (TypeError, ValueError):
        return None
    if not 0 < value <= 10_000_000:
        return None
    return round(value, 2)


def parse_quantity(raw: Any) -> int | None:
    try:
        value = float(raw)
    except (TypeError, ValueError):
        return None
    if value < 0 or value > 100_000 or not value.is_integer():
        return None
    return int(value)


def show_field_error(label: ui.label, message: str | None) -> None:
    if message:
        label.set_text(message)
        label.set_visibility(True)
    else:
        label.set_visibility(False)


def visible_products() -> list[dict[str, Any]]:
    query = state.search.strip().lower()
    items = []
    for product in state.products:
        if state.category != ALL_CATEGORIES and product['category'] != state.category:
            continue
        haystack = f'{product["name"]} {product["description"]}'.lower()
        if query and query not in haystack:
            continue
        items.append(product)

    if state.sort == 'name':
        items.sort(key=lambda item: item['name'].lower())
    elif state.sort == 'price_asc':
        items.sort(key=lambda item: item['price'])
    elif state.sort == 'price_desc':
        items.sort(key=lambda item: item['price'], reverse=True)
    elif state.sort == 'quantity_desc':
        items.sort(key=lambda item: item['quantity'], reverse=True)
    elif state.sort == 'total_desc':
        items.sort(key=lambda item: item['price'] * item['quantity'], reverse=True)
    return items


def total_value(products: list[dict[str, Any]]) -> float:
    return sum(product['price'] * product['quantity'] for product in products)


def open_category(category: str) -> None:
    state.category = category
    ui.navigate.to('/catalog')


# ---------------------------------------------------------------------------
# Стили
# ---------------------------------------------------------------------------

CSS = r'''
:root {
    --brand: #4f46e5;
    --brand-dark: #312e81;
    --brand-soft: #eef2ff;
    --ink: #0f172a;
    --muted: #64748b;
    --muted-2: #94a3b8;
    --line: #e7ecf3;
    --bg: #f5f7fb;
    --card: #ffffff;
    --green: #16a34a;
    --red: #dc2626;
    --shadow: 0 10px 30px rgba(15, 23, 42, 0.06);
}

* { box-sizing: border-box; }

html, body {
    background: var(--bg);
    color: var(--ink);
    font-family: 'Segoe UI', 'Inter', system-ui, -apple-system, BlinkMacSystemFont, sans-serif;
}

.nicegui-content {
    padding: 0 !important;
    gap: 0 !important;
    align-items: stretch !important;
}

.nicegui-header.site-header {
    padding: 0 !important;
    gap: 0 !important;
    background: linear-gradient(120deg, #312e81 0%, #4f46e5 52%, #7c3aed 100%) !important;
    color: #fff;
    box-shadow: 0 12px 32px rgba(49, 46, 129, 0.28);
}

.header-inner {
    width: 100%;
    max-width: 1200px;
    min-height: 70px;
    margin: 0 auto;
    padding: 10px 24px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
}

.brand {
    display: flex;
    align-items: center;
    gap: 12px;
    cursor: pointer;
    user-select: none;
}

.brand-logo {
    width: 46px;
    height: 46px;
    border-radius: 15px;
    background: rgba(255, 255, 255, 0.15);
    border: 1px solid rgba(255, 255, 255, 0.18);
    display: flex;
    align-items: center;
    justify-content: center;
    color: #fff;
    transition: background 0.2s ease, transform 0.2s ease;
}

.brand:hover .brand-logo {
    background: rgba(255, 255, 255, 0.24);
    transform: translateY(-1px);
}

.brand-name {
    color: #fff;
    font-size: 20px;
    font-weight: 800;
    line-height: 1.05;
    letter-spacing: -0.02em;
}

.brand-sub {
    color: rgba(255, 255, 255, 0.68);
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
}

.nav {
    display: flex;
    align-items: center;
    gap: 6px;
    flex-wrap: wrap;
}

a.nav-link,
.nav-link {
    color: rgba(255, 255, 255, 0.82) !important;
    text-decoration: none !important;
    padding: 9px 17px;
    border-radius: 11px;
    font-size: 15px;
    font-weight: 600;
    transition: background 0.18s ease, color 0.18s ease, transform 0.18s ease;
}

a.nav-link:hover,
.nav-link:hover {
    background: rgba(255, 255, 255, 0.13);
    color: #fff !important;
}

a.nav-link.active,
.nav-link.active {
    background: #fff;
    color: #4338ca !important;
    box-shadow: 0 8px 20px rgba(15, 23, 42, 0.18);
}

.page {
    width: 100%;
    max-width: 1200px;
    margin: 0 auto;
    padding: 34px 24px 56px;
    gap: 28px;
}

.hero {
    position: relative;
    overflow: hidden;
    width: 100%;
    border-radius: 28px;
    padding: 54px 50px 62px;
    color: #fff;
    background:
        radial-gradient(circle at 86% 18%, rgba(255, 255, 255, 0.18), transparent 42%),
        linear-gradient(120deg, #312e81 0%, #4f46e5 55%, #7c3aed 100%);
    box-shadow: 0 26px 60px rgba(49, 46, 129, 0.28);
}

.hero::after {
    content: '';
    position: absolute;
    right: -110px;
    bottom: -170px;
    width: 430px;
    height: 430px;
    border-radius: 50%;
    background: rgba(255, 255, 255, 0.08);
    pointer-events: none;
}

.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 8px 14px;
    margin-bottom: 20px;
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.13);
    border: 1px solid rgba(255, 255, 255, 0.22);
    color: rgba(255, 255, 255, 0.92);
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.09em;
    text-transform: uppercase;
}

.hero-title {
    max-width: 720px;
    margin: 0 0 16px;
    color: #fff;
    font-size: clamp(32px, 4.2vw, 54px);
    font-weight: 800;
    line-height: 1.06;
    letter-spacing: -0.035em;
}

.hero-text {
    max-width: 620px;
    margin: 0;
    color: rgba(255, 255, 255, 0.8);
    font-size: 17px;
    line-height: 1.6;
}

.hero-actions {
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    margin-top: 30px;
    position: relative;
    z-index: 2;
}

.hero-btn {
    border-radius: 13px !important;
    padding: 10px 22px !important;
    font-weight: 700 !important;
    letter-spacing: 0.01em;
}

.hero-btn.primary {
    background: #fff !important;
    color: #4338ca !important;
    box-shadow: 0 12px 26px rgba(15, 23, 42, 0.18);
}

.hero-btn.ghost {
    background: transparent !important;
    color: #fff !important;
    border: 1px solid rgba(255, 255, 255, 0.45) !important;
}

.hero-btn.ghost:hover {
    background: rgba(255, 255, 255, 0.1) !important;
}

.stats-grid {
    position: relative;
    z-index: 3;
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 20px;
    width: 100%;
    margin-top: -68px;
    padding: 0 18px;
}

.stat-card {
    display: flex;
    align-items: center;
    gap: 16px;
    padding: 21px 22px;
    background: var(--card);
    border: 1px solid var(--line);
    border-radius: 20px;
    box-shadow: 0 18px 40px rgba(15, 23, 42, 0.1);
}

.stat-icon {
    flex: 0 0 auto;
    width: 50px;
    height: 50px;
    border-radius: 15px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.stat-title {
    color: var(--muted);
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.07em;
    text-transform: uppercase;
}

.stat-value {
    color: var(--ink);
    font-size: 23px;
    font-weight: 800;
    line-height: 1.2;
    letter-spacing: -0.02em;
}

.stat-sub {
    color: var(--muted-2);
    font-size: 12px;
}

.section-head {
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    gap: 18px;
    flex-wrap: wrap;
    width: 100%;
}

.section-title {
    color: var(--ink);
    font-size: 27px;
    font-weight: 800;
    letter-spacing: -0.025em;
    line-height: 1.15;
}

.section-sub {
    color: var(--muted);
    font-size: 14px;
    line-height: 1.5;
}

.categories-grid,
.features-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 20px;
    width: 100%;
}

.category-card {
    display: flex;
    align-items: center;
    gap: 16px;
    padding: 22px;
    background: var(--card);
    border: 1px solid var(--line);
    border-radius: 20px;
    box-shadow: var(--shadow);
    cursor: pointer;
    transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
}

.category-card:hover {
    transform: translateY(-4px);
    border-color: #c7d2fe;
    box-shadow: 0 20px 42px rgba(79, 70, 229, 0.14);
}

.category-icon {
    flex: 0 0 auto;
    width: 56px;
    height: 56px;
    border-radius: 17px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.category-name {
    color: var(--ink);
    font-size: 17px;
    font-weight: 800;
    line-height: 1.2;
}

.category-desc {
    color: var(--muted);
    font-size: 12.5px;
    line-height: 1.4;
}

.category-meta {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-top: 4px;
}

.category-count {
    color: var(--muted-2);
    font-size: 12px;
    font-weight: 600;
}

.category-value {
    color: var(--ink);
    font-size: 12.5px;
    font-weight: 800;
}

.category-arrow {
    color: #cbd5e1;
    margin-left: auto;
    transition: transform 0.2s ease, color 0.2s ease;
}

.category-card:hover .category-arrow {
    color: var(--brand);
    transform: translateX(3px);
}

.products-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(270px, 1fr));
    gap: 22px;
    width: 100%;
}

.product-card {
    display: flex;
    flex-direction: column;
    overflow: hidden;
    background: var(--card);
    border: 1px solid var(--line);
    border-radius: 20px;
    box-shadow: var(--shadow);
    transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
}

.product-card:hover {
    transform: translateY(-5px);
    border-color: #dbe3ef;
    box-shadow: 0 22px 44px rgba(15, 23, 42, 0.12);
}

.product-media {
    position: relative;
    width: 100%;
    height: 188px;
    overflow: hidden;
    background: var(--brand-soft);
}

.product-photo {
    width: 100%;
    height: 100%;
    display: block;
}

.product-photo .q-img__image {
    object-fit: cover;
}

.cat-chip {
    position: absolute;
    top: 12px;
    left: 12px;
    padding: 5px 11px;
    border-radius: 999px;
    color: #fff;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.03em;
    box-shadow: 0 6px 14px rgba(15, 23, 42, 0.18);
}

.product-body {
    display: flex;
    flex-direction: column;
    align-items: stretch;
    gap: 9px;
    width: 100%;
    padding: 17px 18px 16px;
}

.product-title {
    color: var(--ink);
    font-size: 16.5px;
    font-weight: 800;
    line-height: 1.3;
    min-height: 43px;
}

.product-desc {
    display: -webkit-box;
    min-height: 37px;
    overflow: hidden;
    color: var(--muted);
    font-size: 12.5px;
    line-height: 1.45;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
}

.product-line {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    width: 100%;
}

.product-line-bottom {
    padding-top: 10px;
    border-top: 1px solid #f1f5f9;
}

.price {
    color: var(--brand-dark);
    font-size: 19px;
    font-weight: 800;
    letter-spacing: -0.02em;
}

.stock-chip {
    padding: 4px 9px;
    border-radius: 999px;
    background: #ecfdf5;
    color: #047857;
    font-size: 11.5px;
    font-weight: 700;
}

.stock-chip.empty {
    background: #fef2f2;
    color: #b91c1c;
}

.batch-value {
    color: var(--muted-2);
    font-size: 12px;
    font-weight: 600;
}

.card-actions {
    display: flex;
    gap: 2px;
    margin-left: auto;
}

.feature-card {
    display: flex;
    align-items: flex-start;
    gap: 14px;
    padding: 22px;
    background: var(--card);
    border: 1px solid var(--line);
    border-radius: 20px;
    box-shadow: var(--shadow);
}

.feature-icon {
    flex: 0 0 auto;
    width: 48px;
    height: 48px;
    border-radius: 15px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: var(--brand-soft);
    color: var(--brand);
}

.feature-title {
    color: var(--ink);
    font-size: 15.5px;
    font-weight: 800;
}

.feature-text {
    color: var(--muted);
    font-size: 12.5px;
    line-height: 1.5;
}

.page-head {
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    gap: 18px;
    flex-wrap: wrap;
    width: 100%;
}

.breadcrumb {
    display: flex;
    align-items: center;
    gap: 5px;
    font-size: 13px;
    color: var(--muted);
}

a.crumb,
.crumb {
    color: var(--muted) !important;
    text-decoration: none !important;
    font-size: 13px;
    font-weight: 600;
}

a.crumb:hover,
.crumb:hover {
    color: var(--brand) !important;
}

.crumb.active {
    color: var(--brand) !important;
}

.page-title {
    color: var(--ink);
    font-size: 33px;
    font-weight: 800;
    letter-spacing: -0.03em;
    line-height: 1.12;
}

.page-sub {
    color: var(--muted);
    font-size: 14px;
}

.btn-primary {
    background: linear-gradient(120deg, #4f46e5 0%, #7c3aed 100%) !important;
    color: #fff !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    padding: 9px 18px !important;
    box-shadow: 0 10px 24px rgba(79, 70, 229, 0.28);
}

.toolbar {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
    width: 100%;
    padding: 18px;
    background: var(--card);
    border: 1px solid var(--line);
    border-radius: 20px;
    box-shadow: var(--shadow);
}

.toolbar .search-field {
    flex: 1 1 300px;
    min-width: 220px;
}

.toolbar .filter-field {
    flex: 0 1 218px;
    min-width: 175px;
}

.toolbar .q-field--outlined .q-field__control {
    border-radius: 11px;
}

.view-toggle {
    flex: 0 0 auto;
    margin-left: auto;
}

.reset-btn {
    flex: 0 0 auto;
    border-radius: 11px !important;
    font-weight: 600 !important;
}

.results-meta {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 10px;
    width: 100%;
}

.found {
    color: #334155;
    font-size: 14px;
    font-weight: 700;
}

.found-sub {
    color: var(--muted-2);
    font-size: 13px;
}

.empty-state {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 8px;
    width: 100%;
    padding: 52px 24px;
    text-align: center;
    background: var(--card);
    border: 1px dashed #cbd5e1;
    border-radius: 20px;
}

.empty-icon {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 64px;
    height: 64px;
    margin-bottom: 4px;
    border-radius: 20px;
    background: var(--brand-soft);
    color: var(--brand);
}

.empty-title {
    color: var(--ink);
    font-size: 18px;
    font-weight: 800;
}

.empty-text {
    max-width: 420px;
    color: var(--muted);
    font-size: 13.5px;
    line-height: 1.5;
    margin-bottom: 8px;
}

.summary {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 24px;
    width: 100%;
    padding: 25px 28px;
    background: linear-gradient(120deg, #0f172a 0%, #1e293b 55%, #312e81 100%);
    border-radius: 22px;
    box-shadow: 0 22px 44px rgba(15, 23, 42, 0.22);
}

.summary-label {
    color: #cbd5e1;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
}

.summary-value {
    color: #fff;
    font-size: 30px;
    font-weight: 800;
    letter-spacing: -0.03em;
    line-height: 1.15;
}

.summary-stats {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 30px;
}

.metric-label {
    color: #94a3b8;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.07em;
    text-transform: uppercase;
}

.metric-value {
    color: #fff;
    font-size: 18px;
    font-weight: 700;
}

.catalog-table {
    width: 100%;
    overflow: hidden;
    background: var(--card);
    border: 1px solid var(--line) !important;
    border-radius: 20px;
    box-shadow: var(--shadow);
}

.catalog-table thead tr {
    background: #f8fafc;
}

.catalog-table thead th {
    color: #475569;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 0.055em;
    text-transform: uppercase;
}

.catalog-table tbody td {
    border-color: #f1f5f9;
}

.catalog-table tbody tr:hover {
    background: #f8fafc;
}

.row-name {
    color: var(--ink);
    font-size: 14px;
    font-weight: 700;
}

.row-desc {
    max-width: 330px;
    overflow: hidden;
    color: var(--muted-2);
    font-size: 12px;
    text-overflow: ellipsis;
    white-space: nowrap;
}

.table-thumb {
    width: 58px;
    height: 44px;
    border-radius: 10px;
    overflow: hidden;
}

.form-card {
    width: 660px;
    max-width: 94vw;
    padding: 24px !important;
    border-radius: 24px !important;
    background: #fff;
}

.dialog-title {
    color: var(--ink);
    font-size: 21px;
    font-weight: 800;
    letter-spacing: -0.02em;
    line-height: 1.2;
}

.dialog-sub {
    color: var(--muted);
    font-size: 13px;
    line-height: 1.45;
}

.form-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 14px;
    width: 100%;
}

.field {
    display: flex;
    flex-direction: column;
    align-items: stretch;
    gap: 4px;
    width: 100%;
}

.span-2 {
    grid-column: 1 / -1;
}

.field-error {
    color: var(--red);
    font-size: 12px;
    line-height: 1.35;
}

.field .q-field--outlined .q-field__control {
    border-radius: 11px;
}

.calc-box {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
    padding: 14px 18px;
    background: var(--brand-soft);
    border: 1px solid #dbe4ff;
    border-radius: 14px;
}

.calc-label {
    color: #4338ca;
    font-size: 13px;
    font-weight: 700;
}

.calc-value {
    color: var(--brand-dark);
    font-size: 22px;
    font-weight: 800;
    letter-spacing: -0.02em;
}

.confirm-card {
    width: 470px;
    max-width: 92vw;
    padding: 24px !important;
    border-radius: 22px !important;
    background: #fff;
}

.confirm-icon {
    flex: 0 0 auto;
    display: flex;
    align-items: center;
    justify-content: center;
    width: 52px;
    height: 52px;
    border-radius: 16px;
    background: #fee2e2;
    color: var(--red);
}

.site-footer {
    width: 100%;
    margin-top: 10px;
    background: #0f172a;
    color: #94a3b8;
}

.footer-inner {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 12px;
    width: 100%;
    max-width: 1200px;
    margin: 0 auto;
    padding: 28px 24px;
    font-size: 13.5px;
}

.footer-brand {
    color: #fff;
    font-weight: 700;
}

@media (max-width: 900px) {
    .stats-grid,
    .categories-grid,
    .features-grid {
        grid-template-columns: 1fr;
    }

    .stats-grid {
        margin-top: -34px;
        padding: 0 10px;
    }

    .hero {
        padding: 40px 30px 48px;
    }
}

@media (max-width: 640px) {
    .header-inner {
        padding: 9px 14px;
        gap: 10px;
    }

    .brand-sub {
        display: none;
    }

    .brand-logo {
        width: 40px;
        height: 40px;
        border-radius: 13px;
    }

    a.nav-link,
    .nav-link {
        padding: 7px 11px;
        font-size: 13px;
    }

    .page {
        padding: 22px 14px 40px;
        gap: 22px;
    }

    .hero {
        padding: 32px 22px 40px;
        border-radius: 22px;
    }

    .hero-title {
        font-size: 31px;
    }

    .hero-text {
        font-size: 15px;
    }

    .page-title {
        font-size: 27px;
    }

    .toolbar {
        padding: 14px;
    }

    .toolbar .search-field,
    .toolbar .filter-field {
        flex: 1 1 100%;
    }

    .view-toggle {
        margin-left: 0;
        width: 100%;
    }

    .products-grid {
        grid-template-columns: 1fr;
    }

    .form-grid {
        grid-template-columns: 1fr;
    }

    .span-2 {
        grid-column: auto;
    }

    .summary {
        padding: 20px;
    }

    .summary-value {
        font-size: 25px;
    }

    .summary-stats {
        gap: 20px;
    }
}
'''

FOOTER_TEXT = '© 2026 Nova Store — учебный проект на NiceGUI'
FOOTER_TAGLINE = 'Python • NiceGUI • динамический интерфейс'


def setup_page(active: str, title: str) -> None:
    ui.colors(
        primary='#4f46e5',
        secondary='#7c3aed',
        accent='#06b6d4',
        positive='#16a34a',
        negative='#dc2626',
        warning='#f59e0b',
        info='#0ea5e9',
    )
    ui.add_css(CSS)
    ui.page_title(title)
    build_header(active)


def build_header(active: str) -> None:
    with ui.header(elevated=False).classes('site-header'):
        with ui.element('div').classes('header-inner'):
            with ui.element('div').classes('brand').on('click', lambda: ui.navigate.to('/')):
                with ui.element('div').classes('brand-logo'):
                    ui.icon('storefront').classes('text-2xl')
                with ui.element('div'):
                    ui.label('Nova Store').classes('brand-name')
                    ui.label('каталог товаров').classes('brand-sub')
            with ui.element('nav').classes('nav'):
                for label, target, key in [
                    ('Главная', '/', 'home'),
                    ('Каталог', '/catalog', 'catalog'),
                ]:
                    classes = 'nav-link' + (' active' if active == key else '')
                    ui.link(label, target).classes(classes)


def build_footer() -> None:
    with ui.element('footer').classes('site-footer'):
        with ui.element('div').classes('footer-inner'):
            with ui.element('div').classes('footer-brand'):
                ui.label(FOOTER_TEXT).classes('footer-brand')
            ui.label(FOOTER_TAGLINE)


def stat_card(icon: str, title: str, value: str, subtitle: str, color: str, soft: str) -> None:
    with ui.element('div').classes('stat-card'):
        with ui.element('div').classes('stat-icon').style(f'background:{soft};color:{color}'):
            ui.icon(icon).classes('text-2xl')
        with ui.element('div'):
            ui.label(title).classes('stat-title')
            ui.label(value).classes('stat-value')
            ui.label(subtitle).classes('stat-sub')


def category_card(category: str) -> None:
    meta = CATEGORY_META[category]
    items = [product for product in state.products if product['category'] == category]
    with ui.element('div').classes('category-card').on('click', lambda: open_category(category)):
        with ui.element('div').classes('category-icon').style(f'background:{meta["soft"]};color:{meta["color"]}'):
            ui.icon(meta['icon']).classes('text-3xl')
        with ui.element('div').style('flex:1;min-width:0'):
            ui.label(category).classes('category-name')
            ui.label(meta['description']).classes('category-desc')
            with ui.element('div').classes('category-meta'):
                ui.label(f'{len(items)} товаров').classes('category-count')
                ui.label(money(total_value(items))).classes('category-value')
        ui.icon('arrow_forward').classes('category-arrow text-xl')


def feature_card(icon: str, title: str, text: str) -> None:
    with ui.element('div').classes('feature-card'):
        with ui.element('div').classes('feature-icon'):
            ui.icon(icon).classes('text-2xl')
        with ui.element('div'):
            ui.label(title).classes('feature-title')
            ui.label(text).classes('feature-text')


def render_product_card(
    product: dict[str, Any],
    on_edit: Any = None,
    on_delete: Any = None,
) -> None:
    meta = CATEGORY_META[product['category']]
    with ui.element('article').classes('product-card').mark(f'product-{product["id"]}'):
        with ui.element('div').classes('product-media'):
            ui.image(image_url(product)).props('fit=cover').classes('product-photo')
            ui.label(product['category']).classes('cat-chip').style(f'background:{meta["color"]}')
        with ui.element('div').classes('product-body'):
            ui.label(product['name']).classes('product-title')
            ui.label(product['description'] or 'Описание пока не добавлено').classes('product-desc')
            with ui.element('div').classes('product-line'):
                ui.label(money(product['price'])).classes('price')
                stock_classes = 'stock-chip' + ('' if product['quantity'] else ' empty')
                ui.label(f'{product["quantity"]} шт.').classes(stock_classes)
            with ui.element('div').classes('product-line product-line-bottom'):
                ui.label(f'Партия: {money(product["price"] * product["quantity"])}').classes('batch-value')
                if on_edit or on_delete:
                    with ui.element('div').classes('card-actions'):
                        if on_edit:
                            ui.button(icon='edit', on_click=lambda: on_edit(product)) \
                                .props('flat round dense color=primary') \
                                .mark(f'edit-{product["id"]}') \
                                .tooltip('Редактировать')
                        if on_delete:
                            ui.button(icon='delete', on_click=lambda: on_delete(product)) \
                                .props('flat round dense color=negative') \
                                .mark(f'delete-{product["id"]}') \
                                .tooltip('Удалить')


def render_table(items: list[dict[str, Any]], on_edit: Any, on_delete: Any) -> None:
    columns = [
        {'name': 'image', 'label': 'Фото', 'field': 'image', 'align': 'center'},
        {'name': 'name', 'label': 'Товар', 'field': 'name', 'align': 'left'},
        {'name': 'category', 'label': 'Категория', 'field': 'category', 'align': 'left'},
        {'name': 'price', 'label': 'Цена', 'field': 'price', 'align': 'right'},
        {'name': 'quantity', 'label': 'Кол-во', 'field': 'quantity', 'align': 'center'},
        {'name': 'total', 'label': 'Стоимость', 'field': 'total', 'align': 'right'},
        {'name': 'actions', 'label': '', 'field': 'actions', 'align': 'right'},
    ]
    rows = [
        {
            'id': product['id'],
            'image': image_url(product),
            'name': product['name'],
            'description': product['description'] or 'Без описания',
            'category': product['category'],
            'price': money(product['price']),
            'quantity': product['quantity'],
            'total': money(product['price'] * product['quantity']),
        }
        for product in items
    ]
    table = ui.table(
        columns=columns,
        rows=rows,
        row_key='id',
        pagination=0,
        pagination_controls=False,
    ).classes('catalog-table').mark('products-table')

    table.add_slot('body-cell-image', '''
        <q-td :props="props">
            <q-img :src="props.row.image" class="table-thumb" fit="cover" />
        </q-td>
    ''')
    table.add_slot('body-cell-name', '''
        <q-td :props="props">
            <div class="row-name">{{ props.row.name }}</div>
            <div class="row-desc">{{ props.row.description }}</div>
        </q-td>
    ''')
    table.add_slot('body-cell-category', '''
        <q-td :props="props">
            <q-badge outline
                :color="props.row.category === 'Электроника' ? 'indigo'
                    : props.row.category === 'Одежда' ? 'deep-orange' : 'teal'">
                {{ props.row.category }}
            </q-badge>
        </q-td>
    ''')

    with table.add_slot('body-cell-actions'):
        with table.cell('actions'):
            with ui.element('div').style('display:flex;gap:2px;justify-content:flex-end;flex-wrap:nowrap'):
                ui.button(icon='edit').props('flat round dense color=primary').on(
                    'click',
                    js_handler='() => emit(props.row.id)',
                    handler=lambda event: on_edit(find_product(event.args)),
                ).tooltip('Редактировать')
                ui.button(icon='delete').props('flat round dense color=negative').on(
                    'click',
                    js_handler='() => emit(props.row.id)',
                    handler=lambda event: on_delete(find_product(event.args)),
                ).tooltip('Удалить')


def find_product(product_id: Any) -> dict[str, Any] | None:
    try:
        product_id = int(product_id)
    except (TypeError, ValueError):
        return None
    return next((product for product in state.products if product['id'] == product_id), None)


# ---------------------------------------------------------------------------
# Главная страница
# ---------------------------------------------------------------------------


@ui.page('/')
def home_page() -> None:
    setup_page('home', 'Nova Store — каталог товаров')
    total_stock_value = total_value(state.products)
    with ui.column().classes('page'):
        with ui.element('section').classes('hero'):
            with ui.element('div').classes('hero-badge'):
                ui.icon('auto_awesome').classes('text-sm')
                ui.label('Nova Store • каталог 2026')
            ui.label('Всё необходимое — в одном каталоге').classes('hero-title')
            ui.label(
                'Подберите товары по категории, цене и наличию. '
                'Управляйте записями, а итоговую стоимость система посчитает сама.'
            ).classes('hero-text')
            with ui.element('div').classes('hero-actions'):
                ui.button(
                    'Перейти в каталог',
                    icon='storefront',
                    on_click=lambda: ui.navigate.to('/catalog'),
                ).props('unelevated no-caps').classes('hero-btn primary')
                ui.button(
                    'Добавить товар',
                    icon='add',
                    on_click=go_to_add,
                ).props('flat no-caps').classes('hero-btn ghost')

        with ui.element('div').classes('stats-grid'):
            stat_card(
                'inventory_2',
                'Товаров в каталоге',
                str(len(state.products)),
                'актуальных позиций',
                '#4f46e5',
                '#eef2ff',
            )
            stat_card(
                'category',
                'Категорий',
                str(len(CATEGORIES)),
                'направления каталога',
                '#ea580c',
                '#fff7ed',
            )
            stat_card(
                'payments',
                'Стоимость склада',
                money(total_stock_value),
                'по текущим ценам',
                '#0f766e',
                '#ecfdf5',
            )

        with ui.element('div').classes('section-head'):
            with ui.element('div'):
                ui.label('Категории').classes('section-title')
                ui.label('Выберите направление — каталог сразу отфильтруется.').classes('section-sub')
        with ui.element('div').classes('categories-grid'):
            for category in CATEGORIES:
                category_card(category)

        with ui.element('div').classes('section-head'):
            with ui.element('div'):
                ui.label('Хиты каталога').classes('section-title')
                ui.label('Самые запасливые позиции в каждой категории.').classes('section-sub')
            ui.button(
                'Весь каталог',
                icon='arrow_forward',
                on_click=lambda: ui.navigate.to('/catalog'),
            ).props('flat no-caps color=primary')
        featured = []
        for category in CATEGORIES:
            items = [product for product in state.products if product['category'] == category]
            if items:
                featured.append(max(items, key=lambda product: product['quantity']))
        with ui.element('div').classes('products-grid'):
            for product in featured:
                render_product_card(product)

        with ui.element('div').classes('section-head'):
            with ui.element('div'):
                ui.label('Почему удобно').classes('section-title')
                ui.label('Всё, что нужно для быстрой работы с каталогом.').classes('section-sub')
        with ui.element('div').classes('features-grid'):
            feature_card('search', 'Поиск за секунду', 'Ищите товары по названию и описанию без перезагрузки страницы.')
            feature_card('tune', 'Гибкие фильтры', 'Категории, сортировка по цене, количеству и стоимости партии.')
            feature_card('calculate', 'Точные расчёты', 'Итоговая стоимость пересчитывается автоматически при любом изменении.')
    build_footer()


def go_to_add() -> None:
    state.pending_add = True
    state.category = ALL_CATEGORIES
    ui.navigate.to('/catalog')


# ---------------------------------------------------------------------------
# Страница каталога
# ---------------------------------------------------------------------------


@ui.page('/catalog')
def catalog_page() -> None:
    setup_page('catalog', 'Каталог товаров — Nova Store')

    with ui.column().classes('page'):
        with ui.element('div').classes('page-head'):
            with ui.element('div'):
                with ui.element('div').classes('breadcrumb'):
                    ui.link('Главная', '/').classes('crumb')
                    ui.icon('chevron_right').classes('text-xs text-slate-400')
                    ui.label('Каталог').classes('crumb active')
                ui.label('Каталог товаров').classes('page-title')
                ui.label('Поиск, фильтрация, сортировка и управление записями').classes('page-sub')
            ui.button('Добавить товар', icon='add', on_click=lambda: open_product_dialog()) \
                .props('unelevated no-caps').classes('btn-primary').mark('add-product')

        @ui.refreshable
        def results_area() -> None:
            items = visible_products()
            with ui.element('div').classes('results-meta'):
                ui.label(f'Найдено: {len(items)} из {len(state.products)}').classes('found')
                ui.label(f'{sum(product["quantity"] for product in items)} единиц товара').classes('found-sub')
            if not items:
                with ui.element('div').classes('empty-state'):
                    with ui.element('div').classes('empty-icon'):
                        ui.icon('search_off').classes('text-3xl')
                    ui.label('Ничего не найдено').classes('empty-title')
                    ui.label('Попробуйте изменить запрос или сбросить фильтры.').classes('empty-text')
                    ui.button('Сбросить фильтры', icon='restart_alt', on_click=reset_filters) \
                        .props('unelevated no-caps color=primary')
                return

            if state.view == 'table':
                render_table(items, on_edit=open_edit, on_delete=confirm_delete)
            else:
                with ui.element('div').classes('products-grid'):
                    for product in items:
                        render_product_card(product, on_edit=open_edit, on_delete=confirm_delete)

        @ui.refreshable
        def summary_area() -> None:
            items = visible_products()
            total = total_value(items)
            units = sum(product['quantity'] for product in items)
            average = total / units if units else 0
            with ui.element('div').classes('summary'):
                with ui.element('div'):
                    ui.label('Итоговая стоимость выборки').classes('summary-label')
                    ui.label(money(total)).classes('summary-value')
                with ui.element('div').classes('summary-stats'):
                    for label, value in [
                        ('Позиций', str(len(items))),
                        ('Единиц товара', str(units)),
                        ('Средняя цена', money(average) if units else '—'),
                    ]:
                        with ui.element('div'):
                            ui.label(label).classes('metric-label')
                            ui.label(value).classes('metric-value')

        def reset_filters() -> None:
            state.search = ''
            state.category = ALL_CATEGORIES
            state.sort = 'name'
            state.view = 'cards'
            search_input.value = ''
            category_select.value = ALL_CATEGORIES
            sort_select.value = 'name'
            view_toggle.value = 'cards'
            results_area.refresh()
            summary_area.refresh()

        def on_search(event: Any) -> None:
            state.search = (event.value or '').strip()
            results_area.refresh()
            summary_area.refresh()

        def on_category(event: Any) -> None:
            state.category = event.value or ALL_CATEGORIES
            results_area.refresh()
            summary_area.refresh()

        def on_sort(event: Any) -> None:
            state.sort = event.value or 'name'
            results_area.refresh()
            summary_area.refresh()

        def on_view(event: Any) -> None:
            state.view = event.value or 'cards'
            results_area.refresh()

        def open_edit(product: dict[str, Any] | None) -> None:
            if product is not None:
                open_product_dialog(product)

        def confirm_delete(product: dict[str, Any] | None) -> None:
            if product is None:
                return
            with ui.dialog().props('persistent') as dialog, ui.card().classes('confirm-card').mark('confirm-dialog'):
                def close_confirm() -> None:
                    dialog.close()
                    dialog.delete()

                def delete_product() -> None:
                    state.products = [item for item in state.products if item['id'] != product['id']]
                    save_products()
                    ui.notify(f'Товар «{product["name"]}» удалён', type='positive')
                    close_confirm()
                    results_area.refresh()
                    summary_area.refresh()

                with ui.element('div').style('display:flex;align-items:center;gap:14px;flex-wrap:nowrap'):
                    with ui.element('div').classes('confirm-icon'):
                        ui.icon('delete_forever').classes('text-2xl')
                    with ui.element('div'):
                        ui.label('Удалить товар?').classes('dialog-title')
                        ui.label(
                            f'Запись «{product["name"]}» будет удалена без возможности восстановления.'
                        ).classes('dialog-sub')
                with ui.element('div').style('display:flex;justify-content:flex-end;gap:8px;width:100%;margin-top:6px'):
                    ui.button('Отмена', on_click=close_confirm).props('flat no-caps')
                    ui.button('Удалить', icon='delete', on_click=delete_product) \
                        .props('unelevated no-caps color=negative').mark('confirm-delete')
            dialog.open()

        def open_product_dialog(product: dict[str, Any] | None = None) -> None:
            is_edit = product is not None
            with ui.dialog().props('persistent') as dialog, ui.card().classes('form-card').mark('product-dialog'):
                def close_product_dialog() -> None:
                    dialog.close()
                    dialog.delete()

                with ui.element('div').style('display:flex;align-items:flex-start;justify-content:space-between;gap:16px;width:100%'):
                    with ui.element('div'):
                        ui.label('Редактировать товар' if is_edit else 'Новый товар').classes('dialog-title')
                        ui.label(
                            'Измените данные и сохраните запись.'
                            if is_edit else 'Заполните карточку и добавьте товар в каталог.'
                        ).classes('dialog-sub')
                    ui.button(icon='close', on_click=close_product_dialog).props('flat round dense')

                ui.separator()

                with ui.element('div').classes('form-grid'):
                    with ui.element('div').classes('field span-2'):
                        name_input = ui.input(
                            label='Название *',
                            value=product['name'] if is_edit else '',
                            placeholder='Например, Ноутбук Aurora X14',
                        ).props('outlined maxlength=80').classes('w-full').mark('name-input')
                        name_error = ui.label('').classes('field-error')
                        name_error.set_visibility(False)

                    with ui.element('div').classes('field'):
                        category_select = ui.select(
                            CATEGORIES,
                            label='Категория *',
                            value=product['category'] if is_edit else CATEGORIES[0],
                        ).props('outlined').classes('w-full').mark('form-category')
                        category_error = ui.label('').classes('field-error')
                        category_error.set_visibility(False)

                    with ui.element('div').classes('field'):
                        price_input = ui.number(
                            label='Цена, ₽ *',
                            value=product['price'] if is_edit else None,
                            min=0,
                            step=1,
                            on_change=lambda: update_total(),
                        ).props('outlined clearable').classes('w-full').mark('price-input')
                        price_error = ui.label('').classes('field-error')
                        price_error.set_visibility(False)

                    with ui.element('div').classes('field'):
                        qty_input = ui.number(
                            label='Количество, шт. *',
                            value=product['quantity'] if is_edit else 1,
                            min=0,
                            step=1,
                            on_change=lambda: update_total(),
                        ).props('outlined clearable').classes('w-full').mark('qty-input')
                        qty_error = ui.label('').classes('field-error')
                        qty_error.set_visibility(False)

                    with ui.element('div').classes('field'):
                        description_input = ui.textarea(
                            label='Описание',
                            value=product['description'] if is_edit else '',
                            placeholder='Короткое описание товара',
                        ).props('outlined autogrow counter maxlength=300').classes('w-full').mark('description-input')
                        description_error = ui.label('').classes('field-error')
                        description_error.set_visibility(False)

                    with ui.element('div').classes('calc-box span-2'):
                        ui.label('Стоимость партии').classes('calc-label')
                        total_label = ui.label('0 ₽').classes('calc-value').mark('batch-total')

                def update_total() -> None:
                    price_value = parse_price(price_input.value) or 0
                    quantity_value = parse_quantity(qty_input.value) or 0
                    total_label.set_text(money(price_value * quantity_value))

                def save_product() -> None:
                    valid = True

                    name_value = (name_input.value or '').strip()
                    if not 2 <= len(name_value) <= 80:
                        show_field_error(name_error, 'Введите название длиной от 2 до 80 символов')
                        valid = False
                    else:
                        show_field_error(name_error, None)

                    category_value = category_select.value
                    if category_value not in CATEGORIES:
                        show_field_error(category_error, 'Выберите категорию из списка')
                        valid = False
                    else:
                        show_field_error(category_error, None)

                    price_value = parse_price(price_input.value)
                    if price_value is None:
                        show_field_error(price_error, 'Цена должна быть больше 0 и не более 10 000 000 ₽')
                        valid = False
                    else:
                        show_field_error(price_error, None)

                    quantity_value = parse_quantity(qty_input.value)
                    if quantity_value is None:
                        show_field_error(qty_error, 'Количество — целое число от 0 до 100 000')
                        valid = False
                    else:
                        show_field_error(qty_error, None)

                    description_value = (description_input.value or '').strip()
                    if len(description_value) > 300:
                        show_field_error(description_error, 'Описание не должно превышать 300 символов')
                        valid = False
                    else:
                        show_field_error(description_error, None)

                    if not valid or price_value is None or quantity_value is None:
                        ui.notify('Проверьте правильность заполнения полей', type='negative')
                        return

                    if is_edit:
                        product.update({
                            'name': name_value,
                            'category': category_value,
                            'price': price_value,
                            'quantity': quantity_value,
                            'description': description_value,
                        })
                        if product['image'] not in CATEGORY_IMAGES[category_value]:
                            product['image'] = pick_image(category_value)
                        message = f'Товар «{name_value}» обновлён'
                    else:
                        new_id = max((item['id'] for item in state.products), default=0) + 1
                        state.products.append({
                            'id': new_id,
                            'name': name_value,
                            'category': category_value,
                            'price': price_value,
                            'quantity': quantity_value,
                            'description': description_value,
                            'image': pick_image(category_value),
                        })
                        message = f'Товар «{name_value}» добавлен в каталог'

                    save_products()
                    ui.notify(message, type='positive')
                    close_product_dialog()
                    results_area.refresh()
                    summary_area.refresh()

                update_total()

                with ui.element('div').style('display:flex;justify-content:flex-end;gap:8px;width:100%;margin-top:6px'):
                    ui.button('Отмена', on_click=close_product_dialog).props('flat no-caps').mark('cancel-product')
                    ui.button('Сохранить', icon='save', on_click=save_product) \
                        .props('unelevated no-caps color=primary').mark('save-product')

            dialog.open()

        with ui.element('div').classes('toolbar'):
            search_input = ui.input(
                placeholder='Поиск по названию или описанию',
                value=state.search,
                on_change=on_search,
            ).props('outlined dense clearable').classes('search-field').mark('search')
            search_input.add_slot('prepend', '<q-icon name="search" />')
            category_select = ui.select(
                [ALL_CATEGORIES, *CATEGORIES],
                label='Категория',
                value=state.category,
                on_change=on_category,
            ).props('outlined dense').classes('filter-field').mark('category-filter')
            sort_select = ui.select(
                SORT_OPTIONS,
                label='Сортировка',
                value=state.sort,
                on_change=on_sort,
            ).props('outlined dense').classes('filter-field').mark('sort-filter')
            view_toggle = ui.toggle(
                {'cards': 'Карточки', 'table': 'Таблица'},
                value=state.view,
                on_change=on_view,
            ).props('outline no-caps').classes('view-toggle').mark('view-toggle')
            ui.button('Сбросить', icon='restart_alt', on_click=reset_filters) \
                .props('flat no-caps color=grey-8').classes('reset-btn')

        results_area()
        summary_area()

    build_footer()

    if state.pending_add:
        state.pending_add = False
        ui.timer(0.25, lambda: open_product_dialog(), once=True)


if __name__ in {'__main__', '__mp_main__'}:
    ui.run(
        title='Nova Store — каталог товаров',
        host='127.0.0.1',
        port=8080,
        reload=False,
        show=False,
    )
