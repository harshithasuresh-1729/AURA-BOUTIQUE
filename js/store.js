/**
 * AURA BOUTIQUE - Store & LocalStorage State Manager
 * Handles Cart, Wishlist, Orders, Custom Products, and Event Dispatching
 */

class AuraStore {
  constructor() {
    this.STORAGE_KEYS = {
      CART: "aura_cart_items",
      WISHLIST: "aura_wishlist_ids",
      ORDERS: "aura_orders_list",
      PRODUCTS: "aura_custom_products",
      COUPON: "aura_applied_coupon",
      ACTIONS: "aura_launched_actions"
    };

    this.listeners = {};
    this.init();
  }

  init() {
    // Initialize Cart
    if (!localStorage.getItem(this.STORAGE_KEYS.CART)) {
      localStorage.setItem(this.STORAGE_KEYS.CART, JSON.stringify([]));
    }

    // Initialize Wishlist
    if (!localStorage.getItem(this.STORAGE_KEYS.WISHLIST)) {
      // Default wishlist with two popular items
      localStorage.setItem(this.STORAGE_KEYS.WISHLIST, JSON.stringify(["prod-1", "prod-3"]));
    }

    // Initialize Orders with pre-seeded demo orders
    if (!localStorage.getItem(this.STORAGE_KEYS.ORDERS)) {
      localStorage.setItem(this.STORAGE_KEYS.ORDERS, JSON.stringify(window.AURA_DATA.orders));
    }

    // Initialize Products
    if (!localStorage.getItem(this.STORAGE_KEYS.PRODUCTS)) {
      localStorage.setItem(this.STORAGE_KEYS.PRODUCTS, JSON.stringify(window.AURA_DATA.products));
    }

    // Initialize Actions
    if (!localStorage.getItem(this.STORAGE_KEYS.ACTIONS)) {
      localStorage.setItem(this.STORAGE_KEYS.ACTIONS, JSON.stringify(["action-3"]));
    }
  }

  // Event Listener System
  subscribe(event, callback) {
    if (!this.listeners[event]) {
      this.listeners[event] = [];
    }
    this.listeners[event].push(callback);
    return () => {
      this.listeners[event] = this.listeners[event].filter(cb => cb !== callback);
    };
  }

  emit(event, data) {
    if (this.listeners[event]) {
      this.listeners[event].forEach(cb => cb(data));
    }
  }

  // --- PRODUCTS ---
  getProducts() {
    try {
      const data = localStorage.getItem(this.STORAGE_KEYS.PRODUCTS);
      return data ? JSON.parse(data) : window.AURA_DATA.products;
    } catch (e) {
      return window.AURA_DATA.products;
    }
  }

  getProductById(id) {
    const products = this.getProducts();
    return products.find(p => p.id === id) || null;
  }

  addProduct(productData) {
    const products = this.getProducts();
    const newProduct = {
      id: "prod-" + Date.now(),
      rating: 5.0,
      reviewsCount: 1,
      isNew: true,
      isFeatured: false,
      ...productData
    };
    products.unshift(newProduct);
    localStorage.setItem(this.STORAGE_KEYS.PRODUCTS, JSON.stringify(products));
    this.emit("products_updated", products);
    return newProduct;
  }

  updateProduct(id, updatedData) {
    let products = this.getProducts();
    products = products.map(p => (p.id === id ? { ...p, ...updatedData } : p));
    localStorage.setItem(this.STORAGE_KEYS.PRODUCTS, JSON.stringify(products));
    this.emit("products_updated", products);
  }

  deleteProduct(id) {
    let products = this.getProducts();
    products = products.filter(p => p.id !== id);
    localStorage.setItem(this.STORAGE_KEYS.PRODUCTS, JSON.stringify(products));
    this.emit("products_updated", products);
  }

  // --- CART ---
  getCart() {
    try {
      const data = localStorage.getItem(this.STORAGE_KEYS.CART);
      return data ? JSON.parse(data) : [];
    } catch (e) {
      return [];
    }
  }

  addToCart(product, size = null, color = null, quantity = 1) {
    const cart = this.getCart();
    const selectedSize = size || (product.sizes && product.sizes.length ? product.sizes[0] : "Standard");
    const selectedColor = color || (product.colors && product.colors.length ? product.colors[0].name : "Standard");

    // Check if duplicate item (matching id, size, and color) exists
    const existingIndex = cart.findIndex(
      item => item.id === product.id && item.size === selectedSize && item.color === selectedColor
    );

    if (existingIndex > -1) {
      cart[existingIndex].quantity += quantity;
    } else {
      cart.push({
        id: product.id,
        name: product.name,
        category: product.category,
        price: product.price,
        image: product.images && product.images.length ? product.images[0] : "",
        size: selectedSize,
        color: selectedColor,
        quantity: quantity
      });
    }

    localStorage.setItem(this.STORAGE_KEYS.CART, JSON.stringify(cart));
    this.emit("cart_updated", cart);
    return cart;
  }

  updateCartQuantity(index, quantity) {
    const cart = this.getCart();
    if (index >= 0 && index < cart.length) {
      if (quantity <= 0) {
        cart.splice(index, 1);
      } else {
        cart[index].quantity = quantity;
      }
      localStorage.setItem(this.STORAGE_KEYS.CART, JSON.stringify(cart));
      this.emit("cart_updated", cart);
    }
  }

  removeFromCart(index) {
    const cart = this.getCart();
    if (index >= 0 && index < cart.length) {
      cart.splice(index, 1);
      localStorage.setItem(this.STORAGE_KEYS.CART, JSON.stringify(cart));
      this.emit("cart_updated", cart);
    }
  }

  clearCart() {
    localStorage.setItem(this.STORAGE_KEYS.CART, JSON.stringify([]));
    this.emit("cart_updated", []);
  }

  getCartCount() {
    return this.getCart().reduce((sum, item) => sum + item.quantity, 0);
  }

  getCartTotals() {
    const cart = this.getCart();
    const subtotal = cart.reduce((sum, item) => sum + item.price * item.quantity, 0);

    // Coupon logic
    const appliedCoupon = this.getAppliedCoupon();
    let discount = 0;
    if (appliedCoupon && appliedCoupon.code === "AURA15" && subtotal > 0) {
      discount = Math.round(subtotal * 0.15);
    }

    // Shipping logic: Free shipping above ₹999, else ₹99
    const delivery = subtotal > 999 || subtotal === 0 ? 0 : 99;
    const total = Math.max(0, subtotal - discount + delivery);

    return {
      subtotal,
      discount,
      delivery,
      total,
      itemCount: this.getCartCount(),
      appliedCoupon
    };
  }

  applyCoupon(code) {
    if (code.trim().toUpperCase() === "AURA15") {
      const coupon = { code: "AURA15", discountPercent: 15, description: "Flat 15% Festive Boutique Discount" };
      localStorage.setItem(this.STORAGE_KEYS.COUPON, JSON.stringify(coupon));
      this.emit("coupon_updated", coupon);
      return { success: true, message: "Coupon AURA15 applied successfully! (15% OFF)" };
    }
    return { success: false, message: "Invalid promo code. Try 'AURA15'." };
  }

  removeCoupon() {
    localStorage.removeItem(this.STORAGE_KEYS.COUPON);
    this.emit("coupon_updated", null);
  }

  getAppliedCoupon() {
    try {
      const data = localStorage.getItem(this.STORAGE_KEYS.COUPON);
      return data ? JSON.parse(data) : null;
    } catch (e) {
      return null;
    }
  }

  // --- WISHLIST ---
  getWishlist() {
    try {
      const data = localStorage.getItem(this.STORAGE_KEYS.WISHLIST);
      return data ? JSON.parse(data) : [];
    } catch (e) {
      return [];
    }
  }

  isInWishlist(productId) {
    const list = this.getWishlist();
    return list.includes(productId);
  }

  toggleWishlist(productId) {
    let list = this.getWishlist();
    const exists = list.includes(productId);
    if (exists) {
      list = list.filter(id => id !== productId);
    } else {
      list.push(productId);
    }
    localStorage.setItem(this.STORAGE_KEYS.WISHLIST, JSON.stringify(list));
    this.emit("wishlist_updated", list);
    return !exists;
  }

  getWishlistProducts() {
    const ids = this.getWishlist();
    const allProducts = this.getProducts();
    return allProducts.filter(p => ids.includes(p.id));
  }

  getWishlistCount() {
    return this.getWishlist().length;
  }

  // --- ORDERS ---
  getOrders() {
    try {
      const data = localStorage.getItem(this.STORAGE_KEYS.ORDERS);
      return data ? JSON.parse(data) : window.AURA_DATA.orders;
    } catch (e) {
      return window.AURA_DATA.orders;
    }
  }

  createOrder(customerDetails, paymentMethod) {
    const cart = this.getCart();
    if (cart.length === 0) return null;

    const totals = this.getCartTotals();
    const randomIdSuffix = Math.floor(10000 + Math.random() * 90000);
    const orderId = `AURA-2026-${randomIdSuffix}`;

    const newOrder = {
      orderId: orderId,
      date: new Date().toISOString().split("T")[0],
      customer: {
        name: customerDetails.name,
        email: customerDetails.email,
        phone: customerDetails.phone,
        address: `${customerDetails.address}, ${customerDetails.city}, ${customerDetails.state} - ${customerDetails.pincode}`
      },
      items: [...cart],
      subtotal: totals.subtotal,
      discount: totals.discount,
      delivery: totals.delivery,
      total: totals.total,
      paymentMethod: paymentMethod || "UPI (Instant)",
      status: "Processing"
    };

    const orders = this.getOrders();
    orders.unshift(newOrder);
    localStorage.setItem(this.STORAGE_KEYS.ORDERS, JSON.stringify(orders));

    // Clear cart and coupon after successful checkout
    this.clearCart();
    this.removeCoupon();

    this.emit("orders_updated", orders);
    return newOrder;
  }

  updateOrderStatus(orderId, newStatus) {
    let orders = this.getOrders();
    orders = orders.map(o => (o.orderId === orderId ? { ...o, status: newStatus } : o));
    localStorage.setItem(this.STORAGE_KEYS.ORDERS, JSON.stringify(orders));
    this.emit("orders_updated", orders);
  }

  // --- MARKETING ACTIONS ---
  getLaunchedActions() {
    try {
      const data = localStorage.getItem(this.STORAGE_KEYS.ACTIONS);
      return data ? JSON.parse(data) : ["action-3"];
    } catch (e) {
      return ["action-3"];
    }
  }

  toggleMarketingAction(actionId) {
    let actions = this.getLaunchedActions();
    if (actions.includes(actionId)) {
      actions = actions.filter(id => id !== actionId);
    } else {
      actions.push(actionId);
    }
    localStorage.setItem(this.STORAGE_KEYS.ACTIONS, JSON.stringify(actions));
    this.emit("actions_updated", actions);
    return actions.includes(actionId);
  }
}

// Global store instance
window.auraStore = new AuraStore();
