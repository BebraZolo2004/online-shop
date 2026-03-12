import axios from "axios";

const productsDiv = document.getElementById("products");
const cartDiv = document.getElementById("cart");
const checkoutBtn = document.getElementById("checkoutBtn");

let cart = [];

// Получаем товары
async function loadProducts() {
  try {
    const res = await axios.get("http://127.0.0.1:8000/products");
    const products = res.data;
    productsDiv.innerHTML = products.map(p => `
      <div>
        <h3>${p.name}</h3>
        <p>Price: $${p.price}</p>
        <button onclick="addToCart(${p.id})">Add to Cart</button>
      </div>
      <hr>
    `).join('');
  } catch(err) {
    productsDiv.innerHTML = "<p style='color:red'>Ошибка подключения к backend</p>";
  }
}

// Добавляем товар в корзину
window.addToCart = async (id) => {
  try {
    const res = await axios.post("http://127.0.0.1:8000/cart", {product_id: id, quantity: 1});
    await loadCart();
  } catch(err) {
    console.error(err);
  }
}

// Получаем корзину
async function loadCart() {
  try {
    const res = await axios.get("http://127.0.0.1:8000/cart");
    cart = res.data;
    if(cart.length === 0) {
      cartDiv.innerHTML = "Пусто";
    } else {
      cartDiv.innerHTML = cart.map(c => `
        <div>Product ID: ${c.product_id}, Quantity: ${c.quantity}</div>
      `).join('');
    }
  } catch(err) {
    cartDiv.innerHTML = "<p style='color:red'>Ошибка загрузки корзины</p>";
  }
}

// Checkout
checkoutBtn.onclick = async () => {
  try {
    const res = await axios.post("http://127.0.0.1:8000/checkout");
    alert(`Заказ оформлен. Total: $${res.data.total}`);
    await loadCart();
  } catch(err) {
    console.error(err);
  }
}

// Инициализация
loadProducts();
loadCart();