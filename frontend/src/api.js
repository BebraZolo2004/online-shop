const API_URL = "http://localhost:8000"; // backend URL в develop

export async function getProducts() {
  const res = await fetch(`${API_URL}/products`);
  return res.json();
}

export async function addToCart(product_id, quantity) {
  const res = await fetch(`${API_URL}/cart`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ product_id, quantity })
  });
  return res.json();
}

export async function getCart() {
  const res = await fetch(`${API_URL}/cart`);
  return res.json();
}

export async function checkout() {
  const res = await fetch(`${API_URL}/checkout`, { method: "POST" });
  return res.json();
}