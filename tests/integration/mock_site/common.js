// Shared helpers for the local mock replica of SauceDemo used by the
// integration tests. This is NOT part of the shipped automation framework;
// it only exists so the framework's own Page Objects can be exercised
// against a real browser DOM without any network access.

const PRODUCTS = [
  { name: "Sauce Labs Backpack", price: 29.99 },
  { name: "Sauce Labs Bike Light", price: 9.99 },
  { name: "Sauce Labs Bolt T-Shirt", price: 15.99 },
  { name: "Sauce Labs Fleece Jacket", price: 49.99 },
];

function getCart() {
  try {
    return JSON.parse(localStorage.getItem("cart") || "[]");
  } catch (e) {
    return [];
  }
}

function setCart(names) {
  localStorage.setItem("cart", JSON.stringify(names));
}

function money(amount) {
  return "$" + amount.toFixed(2);
}

function slug(name) {
  return name.toLowerCase().replace(/[^a-z0-9]+/g, "-");
}
