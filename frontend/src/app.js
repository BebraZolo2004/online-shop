const API_URL = "http://localhost:8000";

// Получить товары
async function getProducts(search="") {
  const res = await fetch(`${API_URL}/products`);
  let products = await res.json();
  if(search){
    products = products.filter(p => p.name.toLowerCase().includes(search.toLowerCase()));
  }
  return products;
}

// Получить корзину
async function getCart() {
  const res = await fetch(`${API_URL}/cart`);
  return await res.json();
}

// Добавить в корзину
async function addToCart(product_id, quantity) {
  await fetch(`${API_URL}/cart`, {
    method:"POST",
    headers:{"Content-Type":"application/json"},
    body: JSON.stringify({product_id, quantity})
  });
  await renderCart();
}

// Удалить из корзины
async function removeFromCart(product_id) {
  await fetch(`${API_URL}/cart/remove`, {
    method:"POST",
    headers:{"Content-Type":"application/json"},
    body: JSON.stringify({product_id})
  });
  await renderCart();
}

// Checkout
async function checkout() {
  const res = await fetch(`${API_URL}/checkout`, {method:"POST"});
  const data = await res.json();
  alert(`Order placed! Total: $${data.total}`);
  await renderCart();
}

// Очистить корзину
async function clearCart() {
  await fetch(`${API_URL}/cart/clear`, {method:"POST"});
  await renderCart();
}

// Отрисовка товаров
async function renderProducts(search="") {
  const products = await getProducts(search);
  const div = document.getElementById("products");
  div.innerHTML = "";

  products.forEach(p => {
    const card = document.createElement("div");
    card.className = "card";
    card.innerHTML = `
      <img src="${p.image}" alt="${p.name}">
      <h3>${p.name}</h3>
      <div class="price">$${p.price}</div>
      <button>Add to Cart</button>
    `;
    card.querySelector("button").onclick = () => addToCart(p.id, 1);
    div.appendChild(card);
  });
}

// Отрисовка корзины
async function renderCart() {
  const cart = await getCart();
  const cartDiv = document.getElementById("cart");
  cartDiv.innerHTML = "<h2>Cart</h2>";

  if(cart.length === 0){
    cartDiv.innerHTML += "<p>Cart is empty</p>";

    const checkoutBtn = document.createElement("button");
    checkoutBtn.id = "checkout";
    checkoutBtn.disabled = true;
    checkoutBtn.textContent = "Checkout";
    cartDiv.appendChild(checkoutBtn);

    return;
  }

  cart.forEach(item => {
    const div = document.createElement("div");
    div.className = "cart-item";
    div.innerHTML = `
      <span>${item.name} x ${item.quantity}</span>
      <button class="remove-btn" data-id="${item.product_id}">×</button>
    `;
    cartDiv.appendChild(div);
  });

  // Кнопки удаления
  document.querySelectorAll(".remove-btn").forEach(btn => {
    btn.onclick = () => removeFromCart(parseInt(btn.dataset.id));
  });

  // Подсчёт суммы
  const total = cart.reduce((sum, item) => sum + (item.price * item.quantity), 0);
  const totalDiv = document.createElement("div");
  totalDiv.className = "cart-total";
  totalDiv.innerHTML = `<b>Total: $${total}</b>`;
  cartDiv.appendChild(totalDiv);

  // Checkout кнопка
  const checkoutBtn = document.createElement("button");
  checkoutBtn.id = "checkout";
  checkoutBtn.textContent = "Checkout";
  checkoutBtn.onclick = checkout;
  cartDiv.appendChild(checkoutBtn);

  // Clear cart кнопка
  const clearBtn = document.createElement("button");
  clearBtn.textContent = "Clear cart";
  clearBtn.onclick = clearCart;
  cartDiv.appendChild(clearBtn);
}

// Инициализация
document.addEventListener("DOMContentLoaded", () => {
  const searchInput = document.getElementById("search");
  searchInput?.addEventListener("input", () => renderProducts(searchInput.value));

  renderProducts();
  renderCart();
});