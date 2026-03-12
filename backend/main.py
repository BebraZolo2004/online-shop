from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from app.models import Product, CartItem  # оставляем для add_to_cart
from pydantic import BaseModel
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# ------------------------
# Данные товаров
products = [
    {"id": 1, "name": "Apple Watch Ultra", "price": 843, "image": "https://shop.9282922.ru/upload/iblock/662/fxcftjiqqr2s5s6gx4obfzoe7j7l2dz0/apple_watch_ultra_49_mm_korpus_iz_titana_remeshok_trail_sinego_serogo_tsveta.jpg"},
    {"id": 2, "name": "Samsung Galaxy Watch4", "price": 179, "image": "https://shop.9282922.ru/upload/iblock/e77/e777e518ebca6ebac9530ab6c6ce3d7d.jpeg"},
    {"id": 3, "name": "Xiaomi Watch S1", "price": 178, "image": "https://shop.9282922.ru/upload/iblock/017/pzpkpwgscdfee6oxknb1kvho34xmvjc3/smart_chasy_xiaomi_watch_s1_gl_black.jpg"},
    {"id": 4, "name": "Google Pixel Watch", "price": 272, "image": "https://shop.9282922.ru/upload/iblock/a45/5qhy632pqsc9hzt0j9fv1ai2bjds7iyb/umnye_chasy_goole_pixel_watch_41mm_chernyy.jpg"},
    {"id": 5, "name": "Apple AirPods Pro 2", "price": 244, "image": "https://shop.9282922.ru/upload/iblock/01a/3pwt72cwvx6dd7nnartm33pp8iuo42dv/besprovodnye_naushniki_apple_airpods_pro_2_go_pokoleniya_2022.jpg"},
    {"id": 6, "name": "Apple AirPods Max", "price": 678, "image": "https://shop.9282922.ru/upload/iblock/13e/13e1a9433bf6eca1b40607b308f91432.jpg"},
    {"id": 7, "name": "Samsung Galaxy Buds Live", "price": 100, "image": "https://shop.9282922.ru/upload/iblock/56f/56f31112f8d1eff4709e5548ccb07e7e.png"},
    {"id": 8, "name": "Apple MacBook Air", "price": 617, "image": "https://shop.9282922.ru/upload/iblock/248/248f202ae52277082a04286b25cf5cd4.jpeg"},
    {"id": 9, "name": "Apple MacBook Pro 16\" 6 ГБ, 512 ГБ SSD", "price": 2044, "image": "https://shop.9282922.ru/upload/iblock/a0f/a0fd3bea313c68d4562c6673f6022a5f.jpg"},
    {"id": 10, "name": "Sony PlayStation 5", "price": 633, "image": "https://shop.9282922.ru/upload/iblock/054/054e0e8c23b651d00f2735ffd0a0320b.jpeg"},
    {"id": 11, "name": "Nintendo Switch OLED 64 ГБ", "price": 283, "image": "https://shop.9282922.ru/upload/iblock/3c6/ejwpwgwd2t7g52kzmg48xd2ckcth5odo/igrovaya_pristavka_nintendo_switch_oled_64_gb_neon.jpeg"},
    {"id": 12, "name": "Microsoft Xbox Series X 1 ТБ", "price": 500, "image": "https://shop.9282922.ru/upload/iblock/d62/d624516248105c1ba3554f9cc0b2f168.jpeg"},
    {"id": 13, "name": "iPhone 17 Pro Max 256GB", "price": 1367, "image": "https://shop.9282922.ru/upload/iblock/edc/fz83jbw2hp54xcrnsj2p92oulkdaxs05/iphone_17_pro_max_256gb_siniy_deep_blue.webp"},
    {"id": 14, "name": "iPhone 17 Pro 256GB", "price": 1300, "image": "https://shop.9282922.ru/upload/iblock/d18/um92kettfii1y8e2r682j81hffmz0mra/iphone_17_pro_256gb_belyy_silver.webp"},
    {"id": 15, "name": "iPhone 17 256Gb", "price": 822, "image": "https://shop.9282922.ru/upload/iblock/56a/odckhaf56z67ot5u0ugldlos8kpzjr86/iphone_17_256gb_black_chernyy.webp"},
    {"id": 16, "name": "Samsung Galaxy S23 Ultra 12/256GB", "price": 878, "image": "https://shop.9282922.ru/upload/iblock/c2a/xtv69biohw0858rkr9z212utgdgrd1ui/smartfon_samsung_galaxy_s23_ultra_12_256gb_chernyy_fantom.jpg"},
    {"id": 17, "name": "Samsung Galaxy S23 Plus", "price": 844, "image": "https://shop.9282922.ru/upload/iblock/eee/tj6j88anhbda4uopnm5wrvxg5wgbq54t/smartfon_samsung_galaxy_s23_12_512gb_zelenyy.jpg"},
    {"id": 18, "name": "Samsung Galaxy S22 Ultra 12/256GB", "price": 811, "image": "https://shop.9282922.ru/upload/iblock/3c8/smartfon_samsung_galaxy_s22_ultra_12_1024gb_belyy_fantom.png"},
    {"id": 19, "name": "Google Pixel 6 Pro 12/128GB", "price": 511, "image": "https://shop.9282922.ru/upload/iblock/03f/03f345a18232fd85ead0f6209dc71585.jpeg"},
    {"id": 20, "name": "Google Pixel 7 8/128", "price": 556, "image": "https://shop.9282922.ru/upload/iblock/bd5/5a0w3lqy2xaiajt68higx518elzhapty/smartfon_google_pixel_7_8_128_snow.jpg"},
    {"id": 21, "name": "Pixel 7 Pro 12/256", "price": 922, "image": "https://shop.9282922.ru/upload/iblock/1ff/wfpz5djt5eu2lbvh5e1h9010mfgm62md/smartfon_google_pixel_7_pro_12_256_obsidian.jpg"}
]

cart = []

# ------------------------
# API для фронтенда
@app.get("/products")
def get_products():
    return products

@app.get("/cart")
def get_cart():
    return cart

@app.post("/cart")
def add_to_cart(item: CartItem):
    for c in cart:
        if c['product_id'] == item.product_id:
            c['quantity'] += item.quantity
            return c
    product = next((p for p in products if p["id"] == item.product_id), None)
    if product:
        cart_item = {
            "product_id": item.product_id,
            "quantity": item.quantity,
            "name": product["name"],
            "price": product["price"]
        }
        cart.append(cart_item)
        return cart_item
    return {"error": "Product not found"}

# --- Исправляем удаление ---
class CartRemoveItem(BaseModel):
    product_id: int

@app.post("/cart/remove")
def remove_from_cart(item: CartRemoveItem):
    global cart
    cart = [c for c in cart if c["product_id"] != item.product_id]
    return {"status":"removed"}

@app.post("/checkout")
def checkout():
    total = sum([c['price'] * c['quantity'] for c in cart])
    cart.clear()
    return {"message": "Order placed", "total": total}

@app.post("/cart/clear")
def clear_cart():
    cart.clear()
    return {"status": "cleared"}
# Подключаем frontend
FRONTEND_DIR = os.path.join(os.path.dirname(__file__), "../frontend/dist")

assets_path = os.path.join(FRONTEND_DIR, "assets")
if os.path.exists(assets_path):
    app.mount("/assets", StaticFiles(directory=assets_path), name="assets")

@app.get("/")
def serve_frontend():
    return FileResponse(os.path.join(FRONTEND_DIR, "index.html"))