/**
 * AURA BOUTIQUE - Main Application Controller
 * Handles Navigation, Views, Filters, Modals, Cart, Wishlist, and Checkout
 */

class AuraApp {
  constructor() {
    this.currentMode = "store"; // "store" | "admin"
    this.currentFilter = {
      category: "all",
      search: "",
      maxPrice: 4000,
      size: "all",
      sort: "popular"
    };

    this.selectedDetailProduct = null;
    this.selectedDetailSize = null;
    this.selectedDetailColor = null;
    this.selectedDetailQuantity = 1;

    this.init();
  }

  init() {
    this.bindGlobalEvents();
    this.renderCatalog();
    this.updateHeaderBadges();
    this.setupStoreSubscribers();

    // Telemetry Event Tracking: Initial Page View
    if (window.auraAPI) {
      window.auraAPI.trackEvent("page_view", { metadata: { section: "home", url: window.location.href } });
    }

    // Init Lucide icons
    if (window.lucide) window.lucide.createIcons();
  }

  setupStoreSubscribers() {
    window.auraStore.subscribe("cart_updated", () => {
      this.updateHeaderBadges();
      this.renderCartDrawer();
      this.renderCheckoutSummary();
    });

    window.auraStore.subscribe("wishlist_updated", () => {
      this.updateHeaderBadges();
      this.renderCatalog();
      this.renderWishlistDrawer();
    });

    window.auraStore.subscribe("products_updated", () => {
      this.renderCatalog();
      if (window.auraContentGen) {
        window.auraContentGen.populateProductSelect();
      }
    });

    window.auraStore.subscribe("coupon_updated", () => {
      this.renderCartDrawer();
      this.renderCheckoutSummary();
    });
  }

  bindGlobalEvents() {
    // Mode Switcher (Storefront <-> Admin / AI Marketing Hub)
    const adminToggles = document.querySelectorAll(".admin-mode-toggle");
    adminToggles.forEach(btn => {
      btn.addEventListener("click", () => this.toggleAdminMode());
    });

    // Mobile Nav Drawer
    const mobileMenuBtn = document.getElementById("mobile-menu-toggle");
    const navMenu = document.getElementById("nav-menu");
    if (mobileMenuBtn && navMenu) {
      mobileMenuBtn.addEventListener("click", () => {
        navMenu.classList.toggle("mobile-open");
      });

      // Close menu on navigation link click
      navMenu.querySelectorAll(".nav-link").forEach(link => {
        link.addEventListener("click", () => navMenu.classList.remove("mobile-open"));
      });
    }

    // Header Sticky Scroll
    const header = document.querySelector(".site-header");
    window.addEventListener("scroll", () => {
      if (header) {
        if (window.scrollY > 40) {
          header.classList.add("scrolled");
        } else {
          header.classList.remove("scrolled");
        }
      }
    });

    // Search Input in Catalog
    const searchInput = document.getElementById("catalog-search-input");
    if (searchInput) {
      let searchTimeout;
      searchInput.addEventListener("input", (e) => {
        this.currentFilter.search = e.target.value.toLowerCase().trim();
        this.renderCatalog();

        clearTimeout(searchTimeout);
        if (this.currentFilter.search.length >= 2 && window.auraAPI) {
          searchTimeout = setTimeout(() => {
            window.auraAPI.trackEvent("search", { metadata: { query: this.currentFilter.search } });
          }, 600);
        }
      });
    }

    // Category Tabs in Catalog
    const categoryTabs = document.querySelectorAll(".category-tab");
    categoryTabs.forEach(tab => {
      tab.addEventListener("click", () => {
        categoryTabs.forEach(t => t.classList.remove("active"));
        tab.classList.add("active");
        this.currentFilter.category = tab.getAttribute("data-category");
        this.renderCatalog();

        if (window.auraAPI && this.currentFilter.category !== "all") {
          window.auraAPI.trackEvent("category_view", { category: this.currentFilter.category });
        }
      });
    });

    // Sorting Dropdown
    const sortSelect = document.getElementById("catalog-sort-select");
    if (sortSelect) {
      sortSelect.addEventListener("change", (e) => {
        this.currentFilter.sort = e.target.value;
        this.renderCatalog();
      });
    }

    // Price Filter Dropdown
    const priceSelect = document.getElementById("catalog-price-select");
    if (priceSelect) {
      priceSelect.addEventListener("change", (e) => {
        const val = e.target.value;
        this.currentFilter.maxPrice = val === "all" ? 4000 : parseInt(val, 10);
        this.renderCatalog();
      });
    }

    // Size Filter Dropdown
    const sizeSelect = document.getElementById("catalog-size-select");
    if (sizeSelect) {
      sizeSelect.addEventListener("change", (e) => {
        this.currentFilter.size = e.target.value;
        this.renderCatalog();
      });
    }

    // Cart Drawer Toggle
    const cartTriggers = document.querySelectorAll(".open-cart-btn");
    cartTriggers.forEach(btn => {
      btn.addEventListener("click", () => this.toggleCartDrawer(true));
    });

    const closeCartBtn = document.getElementById("cart-drawer-close");
    const cartBackdrop = document.getElementById("cart-drawer-backdrop");
    if (closeCartBtn) closeCartBtn.addEventListener("click", () => this.toggleCartDrawer(false));
    if (cartBackdrop) {
      cartBackdrop.addEventListener("click", (e) => {
        if (e.target === cartBackdrop) this.toggleCartDrawer(false);
      });
    }

    // Wishlist Drawer Toggle
    const wishlistTriggers = document.querySelectorAll(".open-wishlist-btn");
    wishlistTriggers.forEach(btn => {
      btn.addEventListener("click", () => this.toggleWishlistDrawer(true));
    });

    const closeWishlistBtn = document.getElementById("wishlist-drawer-close");
    const wishlistBackdrop = document.getElementById("wishlist-drawer-backdrop");
    if (closeWishlistBtn) closeWishlistBtn.addEventListener("click", () => this.toggleWishlistDrawer(false));
    if (wishlistBackdrop) {
      wishlistBackdrop.addEventListener("click", (e) => {
        if (e.target === wishlistBackdrop) this.toggleWishlistDrawer(false);
      });
    }

    // Checkout Flow Modal Triggers
    const checkoutTriggers = document.querySelectorAll(".proceed-to-checkout-btn");
    checkoutTriggers.forEach(btn => {
      btn.addEventListener("click", () => {
        this.toggleCartDrawer(false);
        this.openCheckoutModal();
      });
    });

    const closeCheckoutBtn = document.getElementById("checkout-modal-close");
    if (closeCheckoutBtn) closeCheckoutBtn.addEventListener("click", () => this.closeCheckoutModal());

    // Payment method tabs inside checkout
    const paymentTabs = document.querySelectorAll(".payment-tab");
    paymentTabs.forEach(tab => {
      tab.addEventListener("click", () => {
        paymentTabs.forEach(t => t.classList.remove("active"));
        tab.classList.add("active");
        const method = tab.getAttribute("data-method");
        this.switchPaymentMethod(method);
      });
    });

    // Checkout Form Submit
    const checkoutForm = document.getElementById("checkout-form");
    if (checkoutForm) {
      checkoutForm.addEventListener("submit", (e) => this.handlePlaceOrder(e));
    }

    // Contact Form Submit
    const contactForm = document.getElementById("boutique-contact-form");
    if (contactForm) {
      contactForm.addEventListener("submit", (e) => {
        e.preventDefault();
        this.showToast("✨ Thank you! Your message has been sent to our concierge.", "toast-success");
        contactForm.reset();
      });
    }

    // Size Guide Modal
    const closeSizeGuide = document.getElementById("size-guide-close");
    if (closeSizeGuide) {
      closeSizeGuide.addEventListener("click", () => this.toggleSizeGuideModal(false));
    }
  }

  // --- VIEW MODE CONTROLLER (Storefront vs. Admin) ---
  toggleAdminMode() {
    this.currentMode = this.currentMode === "store" ? "admin" : "store";
    const storeView = document.getElementById("storefront-view");
    const adminView = document.getElementById("admin-view");

    if (this.currentMode === "admin") {
      if (storeView) storeView.style.display = "none";
      if (adminView) adminView.style.display = "flex";
      window.scrollTo(0, 0);
      if (window.auraMarketing) {
        window.auraMarketing.switchTab("analytics");
      }
      this.showToast("📊 Switched to AI Marketing & SME Admin Portal", "toast-gold");
    } else {
      if (adminView) adminView.style.display = "none";
      if (storeView) storeView.style.display = "block";
      window.scrollTo(0, 0);
      this.showToast("✨ Switched to AURA BOUTIQUE Storefront", "toast-rose");
    }

    if (window.lucide) window.lucide.createIcons();
  }

  // --- CATALOG & PRODUCT RENDERING ---
  renderCatalog() {
    const grid = document.getElementById("catalog-products-grid");
    if (!grid) return;

    let products = window.auraStore.getProducts();

    // 1. Category Filter
    if (this.currentFilter.category !== "all") {
      products = products.filter(p => p.category === this.currentFilter.category);
    }

    // 2. Search Filter
    if (this.currentFilter.search) {
      const q = this.currentFilter.search;
      products = products.filter(
        p => p.name.toLowerCase().includes(q) ||
             p.category.toLowerCase().includes(q) ||
             (p.description && p.description.toLowerCase().includes(q))
      );
    }

    // 3. Price Filter
    if (this.currentFilter.maxPrice < 4000) {
      products = products.filter(p => p.price <= this.currentFilter.maxPrice);
    }

    // 4. Size Filter
    if (this.currentFilter.size !== "all") {
      products = products.filter(p => p.sizes && p.sizes.includes(this.currentFilter.size));
    }

    // 5. Sorting
    if (this.currentFilter.sort === "price-low") {
      products.sort((a, b) => a.price - b.price);
    } else if (this.currentFilter.sort === "price-high") {
      products.sort((a, b) => b.price - a.price);
    } else if (this.currentFilter.sort === "newest") {
      products.sort((a, b) => (b.isNew ? 1 : 0) - (a.isNew ? 1 : 0));
    } else { // popular
      products.sort((a, b) => b.reviewsCount - a.reviewsCount);
    }

    if (products.length === 0) {
      grid.innerHTML = `
        <div style="grid-column: 1 / -1; text-align: center; padding: 60px 20px;">
          <h3 class="font-serif" style="font-size: 1.5rem; margin-bottom: 8px;">No Pieces Found</h3>
          <p class="text-muted">Try adjusting your filters or search keywords.</p>
          <button class="btn btn-secondary btn-sm" style="margin-top: 16px;" onclick="window.auraApp.resetFilters()">Reset All Filters</button>
        </div>
      `;
      return;
    }

    grid.innerHTML = products.map(product => {
      const isWishlisted = window.auraStore.isInWishlist(product.id);
      const colorDots = product.colors && product.colors.length
        ? product.colors.map(c => `<span class="color-dot" style="background-color: ${c.hex};" title="${c.name}"></span>`).join("")
        : "";

      return `
        <div class="product-card" data-product-id="${product.id}">
          <div class="product-thumb">
            <img src="${product.images[0]}" alt="${product.name}" loading="lazy">
            <div class="product-badges">
              ${product.isNew ? '<span class="badge badge-rose">New Arrival</span>' : ''}
              ${product.discount ? `<span class="badge badge-gold">15% Off</span>` : ''}
            </div>
            <button 
              class="product-wishlist-btn ${isWishlisted ? 'active' : ''}" 
              title="Add to Wishlist"
              onclick="window.auraApp.handleToggleWishlist('${product.id}')"
            >
              <i data-lucide="heart" ${isWishlisted ? 'style="fill:#C98A8A; color:#C98A8A;"' : ''}></i>
            </button>
          </div>
          <div class="product-info">
            <span class="product-category">${product.category}</span>
            <h4 class="product-name">${product.name}</h4>
            
            <div class="product-rating">
              <span class="stars">★★★★★</span>
              <span>${product.rating} (${product.reviewsCount})</span>
            </div>

            <div class="product-color-swatches">
              ${colorDots}
            </div>

            <div class="product-price-row">
              <span class="current-price">₹${product.price.toLocaleString("en-IN")}</span>
              ${product.originalPrice ? `<span class="original-price">₹${product.originalPrice.toLocaleString("en-IN")}</span>` : ''}
            </div>

            <div class="product-actions">
              <button class="btn btn-secondary btn-sm" onclick="window.auraApp.openProductModal('${product.id}')">
                View Details
              </button>
              <button class="btn btn-primary btn-sm" onclick="window.auraApp.quickAddToCart('${product.id}')">
                Add to Cart
              </button>
            </div>
          </div>
        </div>
      `;
    }).join("");

    if (window.lucide) window.lucide.createIcons();
  }

  resetFilters() {
    this.currentFilter = {
      category: "all",
      search: "",
      maxPrice: 4000,
      size: "all",
      sort: "popular"
    };

    const searchInput = document.getElementById("catalog-search-input");
    if (searchInput) searchInput.value = "";

    const priceSelect = document.getElementById("catalog-price-select");
    if (priceSelect) priceSelect.value = "all";

    const sizeSelect = document.getElementById("catalog-size-select");
    if (sizeSelect) sizeSelect.value = "all";

    const sortSelect = document.getElementById("catalog-sort-select");
    if (sortSelect) sortSelect.value = "popular";

    document.querySelectorAll(".category-tab").forEach(tab => {
      if (tab.getAttribute("data-category") === "all") tab.classList.add("active");
      else tab.classList.remove("active");
    });

    this.renderCatalog();
  }

  // --- PRODUCT DETAILS MODAL ---
  openProductModal(productId) {
    const product = window.auraStore.getProductById(productId);
    if (!product) return;

    // Telemetry Event Tracking: Product View
    if (window.auraAPI) {
      window.auraAPI.trackEvent("product_view", {
        product_id: product.id,
        category: product.category,
        metadata: { name: product.name, price: product.price }
      });
    }

    this.selectedDetailProduct = product;
    this.selectedDetailSize = product.sizes && product.sizes.length ? product.sizes[0] : "Standard";
    this.selectedDetailColor = product.colors && product.colors.length ? product.colors[0].name : "Standard";
    this.selectedDetailQuantity = 1;

    const modal = document.getElementById("product-detail-modal");
    if (!modal) return;

    // Set Main Image
    const mainImg = document.getElementById("modal-main-image");
    if (mainImg) mainImg.src = product.images[0];

    // Set Thumbnails
    const thumbsContainer = document.getElementById("modal-thumbnails");
    if (thumbsContainer) {
      thumbsContainer.innerHTML = product.images.map((imgUrl, idx) => `
        <div class="thumb-item ${idx === 0 ? 'active' : ''}" onclick="window.auraApp.setDetailMainImage('${imgUrl}', this)">
          <img src="${imgUrl}" alt="Thumbnail ${idx + 1}">
        </div>
      `).join("");
    }

    // Set Info
    document.getElementById("modal-product-title").innerText = product.name;
    document.getElementById("modal-product-price").innerText = `₹${product.price.toLocaleString("en-IN")}`;
    document.getElementById("modal-product-category").innerText = product.category.toUpperCase();
    document.getElementById("modal-product-desc").innerText = product.description;
    document.getElementById("modal-product-fabric").innerText = product.fabric || "Artisanal Boutique Fabric";
    document.getElementById("modal-product-care").innerText = product.care || "Dry clean or gentle hand wash.";

    // Set Size Pills
    const sizeContainer = document.getElementById("modal-size-pills");
    if (sizeContainer) {
      sizeContainer.innerHTML = product.sizes.map((size, idx) => `
        <button class="size-pill ${idx === 0 ? 'active' : ''}" onclick="window.auraApp.setDetailSize('${size}', this)">
          ${size}
        </button>
      `).join("");
    }

    // Set Color Pills
    const colorContainer = document.getElementById("modal-color-options");
    if (colorContainer) {
      colorContainer.innerHTML = product.colors.map((c, idx) => `
        <button class="color-option ${idx === 0 ? 'active' : ''}" onclick="window.auraApp.setDetailColor('${c.name}', this)">
          <span class="color-dot" style="background-color: ${c.hex};"></span>
          ${c.name}
        </button>
      `).join("");
    }

    // Set Quantity
    document.getElementById("modal-quantity-input").value = "1";

    modal.classList.add("active");
    if (window.lucide) window.lucide.createIcons();
  }

  closeProductModal() {
    const modal = document.getElementById("product-detail-modal");
    if (modal) modal.classList.remove("active");
  }

  setDetailMainImage(url, el) {
    const mainImg = document.getElementById("modal-main-image");
    if (mainImg) mainImg.src = url;
    document.querySelectorAll(".thumb-item").forEach(th => th.classList.remove("active"));
    if (el) el.classList.add("active");
  }

  setDetailSize(size, el) {
    this.selectedDetailSize = size;
    document.querySelectorAll(".size-pill").forEach(p => p.classList.remove("active"));
    if (el) el.classList.add("active");
  }

  setDetailColor(colorName, el) {
    this.selectedDetailColor = colorName;
    document.querySelectorAll(".color-option").forEach(p => p.classList.remove("active"));
    if (el) el.classList.add("active");
  }

  updateDetailQuantity(delta) {
    const input = document.getElementById("modal-quantity-input");
    if (!input) return;
    let qty = parseInt(input.value, 10) || 1;
    qty = Math.max(1, Math.min(10, qty + delta));
    input.value = qty;
    this.selectedDetailQuantity = qty;
  }

  addDetailToCart() {
    if (!this.selectedDetailProduct) return;
    window.auraStore.addToCart(
      this.selectedDetailProduct,
      this.selectedDetailSize,
      this.selectedDetailColor,
      this.selectedDetailQuantity
    );

    // Telemetry Event Tracking: Add to Cart
    if (window.auraAPI) {
      window.auraAPI.trackEvent("add_to_cart", {
        product_id: this.selectedDetailProduct.id,
        category: this.selectedDetailProduct.category,
        metadata: {
          name: this.selectedDetailProduct.name,
          price: this.selectedDetailProduct.price,
          size: this.selectedDetailSize,
          quantity: this.selectedDetailQuantity
        }
      });
    }

    this.closeProductModal();
    this.showToast(`✨ Added "${this.selectedDetailProduct.name}" to your shopping bag!`, "toast-success");
    this.toggleCartDrawer(true);
  }

  buyDetailNow() {
    if (!this.selectedDetailProduct) return;
    window.auraStore.addToCart(
      this.selectedDetailProduct,
      this.selectedDetailSize,
      this.selectedDetailColor,
      this.selectedDetailQuantity
    );

    if (window.auraAPI) {
      window.auraAPI.trackEvent("add_to_cart", {
        product_id: this.selectedDetailProduct.id,
        category: this.selectedDetailProduct.category
      });
    }

    this.closeProductModal();
    this.openCheckoutModal();
  }

  quickAddToCart(productId) {
    const prod = window.auraStore.getProductById(productId);
    if (prod) {
      window.auraStore.addToCart(prod, prod.sizes ? prod.sizes[0] : "Standard", prod.colors ? prod.colors[0].name : "Standard", 1);

      if (window.auraAPI) {
        window.auraAPI.trackEvent("add_to_cart", {
          product_id: prod.id,
          category: prod.category,
          metadata: { name: prod.name, price: prod.price }
        });
      }

      this.showToast(`✨ Added "${prod.name}" to cart!`, "toast-success");
      this.toggleCartDrawer(true);
    }
  }

  // --- WISHLIST ---
  handleToggleWishlist(productId) {
    const added = window.auraStore.toggleWishlist(productId);
    const prod = window.auraStore.getProductById(productId);
    const name = prod ? prod.name : "Item";

    if (window.auraAPI) {
      window.auraAPI.trackEvent(added ? "wishlist_add" : "wishlist_remove", {
        product_id: productId,
        category: prod ? prod.category : null
      });
    }

    if (added) {
      this.showToast(`Saved "${name}" to your wishlist.`, "toast-rose");
    } else {
      this.showToast(`Removed "${name}" from wishlist.`);
    }
  }

  toggleWishlistDrawer(open) {
    const backdrop = document.getElementById("wishlist-drawer-backdrop");
    if (backdrop) backdrop.classList.toggle("active", open);
    if (open) this.renderWishlistDrawer();
  }

  renderWishlistDrawer() {
    const container = document.getElementById("wishlist-items-container");
    if (!container) return;

    const items = window.auraStore.getWishlistProducts();
    if (items.length === 0) {
      container.innerHTML = `
        <div style="text-align:center; padding:50px 20px;">
          <p class="font-serif" style="font-size:1.3rem; margin-bottom:8px;">Your Wishlist is Empty</p>
          <p class="text-muted">Save your favorite boutique silhouettes to explore anytime.</p>
        </div>
      `;
      return;
    }

    container.innerHTML = items.map(p => `
      <div class="cart-item">
        <div class="cart-item-img">
          <img src="${p.images[0]}" alt="${p.name}">
        </div>
        <div class="cart-item-details">
          <h4 class="cart-item-title">${p.name}</h4>
          <span class="cart-item-meta">${p.category.toUpperCase()}</span>
          <div class="cart-item-bottom">
            <span class="cart-item-price">₹${p.price.toLocaleString("en-IN")}</span>
            <div style="display:flex; gap:10px;">
              <button class="btn btn-primary btn-sm" onclick="window.auraApp.quickAddToCart('${p.id}')">Add to Cart</button>
              <button class="cart-item-remove" onclick="window.auraApp.handleToggleWishlist('${p.id}')">Remove</button>
            </div>
          </div>
        </div>
      </div>
    `).join("");
  }

  // --- CART DRAWER ---
  toggleCartDrawer(open) {
    const backdrop = document.getElementById("cart-drawer-backdrop");
    if (backdrop) backdrop.classList.toggle("active", open);
    if (open) this.renderCartDrawer();
  }

  renderCartDrawer() {
    const body = document.getElementById("cart-items-container");
    const countEl = document.getElementById("cart-drawer-count");
    if (!body) return;

    const cart = window.auraStore.getCart();
    const totals = window.auraStore.getCartTotals();

    if (countEl) countEl.innerText = `(${totals.itemCount} items)`;

    if (cart.length === 0) {
      body.innerHTML = `
        <div style="text-align:center; padding:60px 20px;">
          <p class="font-serif" style="font-size:1.35rem; margin-bottom:8px;">Your Bag is Empty</p>
          <p class="text-muted">Discover our curated boutique pieces to make your moments memorable.</p>
          <button class="btn btn-primary btn-sm" style="margin-top:18px;" onclick="window.auraApp.toggleCartDrawer(false)">Start Shopping</button>
        </div>
      `;
      document.getElementById("cart-subtotal").innerText = "₹0";
      document.getElementById("cart-discount").innerText = "-₹0";
      document.getElementById("cart-delivery").innerText = "₹0";
      document.getElementById("cart-grand-total").innerText = "₹0";
      return;
    }

    body.innerHTML = cart.map((item, index) => `
      <div class="cart-item">
        <div class="cart-item-img">
          <img src="${item.image}" alt="${item.name}">
        </div>
        <div class="cart-item-details">
          <h4 class="cart-item-title">${item.name}</h4>
          <span class="cart-item-meta">Size: ${item.size} | Color: ${item.color}</span>
          <div class="cart-item-bottom">
            <div class="quantity-stepper" style="height:28px;">
              <button class="stepper-btn" onclick="window.auraStore.updateCartQuantity(${index}, ${item.quantity - 1})">-</button>
              <span class="stepper-input" style="line-height:28px;">${item.quantity}</span>
              <button class="stepper-btn" onclick="window.auraStore.updateCartQuantity(${index}, ${item.quantity + 1})">+</button>
            </div>
            <span class="cart-item-price">₹${(item.price * item.quantity).toLocaleString("en-IN")}</span>
            <button class="cart-item-remove" onclick="window.auraStore.removeFromCart(${index})">Remove</button>
          </div>
        </div>
      </div>
    `).join("");

    // Update Summary
    document.getElementById("cart-subtotal").innerText = `₹${totals.subtotal.toLocaleString("en-IN")}`;
    document.getElementById("cart-discount").innerText = totals.discount > 0 ? `-₹${totals.discount.toLocaleString("en-IN")}` : "-₹0";
    document.getElementById("cart-delivery").innerText = totals.delivery === 0 ? "FREE" : `₹${totals.delivery}`;
    document.getElementById("cart-grand-total").innerText = `₹${totals.total.toLocaleString("en-IN")}`;

    const couponStatus = document.getElementById("cart-coupon-status");
    if (couponStatus) {
      if (totals.appliedCoupon) {
        couponStatus.innerHTML = `<span style="color:var(--status-success); font-size:0.8rem; font-weight:600;">✓ Coupon ${totals.appliedCoupon.code} Applied (15% OFF)</span> <button style="font-size:0.75rem; text-decoration:underline;" onclick="window.auraStore.removeCoupon()">Remove</button>`;
      } else {
        couponStatus.innerHTML = "";
      }
    }
  }

  applyCouponCode() {
    const input = document.getElementById("cart-coupon-input");
    if (!input) return;
    const res = window.auraStore.applyCoupon(input.value);
    this.showToast(res.message, res.success ? "toast-success" : "toast-rose");
    if (res.success) input.value = "";
  }

  // --- CHECKOUT & ORDER COMPLETION ---
  openCheckoutModal() {
    const cart = window.auraStore.getCart();
    if (cart.length === 0) {
      this.showToast("Your cart is empty. Add a product first!");
      return;
    }

    // Telemetry Event Tracking: Checkout Started
    if (window.auraAPI) {
      window.auraAPI.trackEvent("checkout_started", {
        metadata: {
          itemsCount: cart.length,
          subtotal: window.auraStore.getCartTotals().subtotal
        }
      });
    }

    const modal = document.getElementById("checkout-modal");
    if (modal) {
      modal.classList.add("active");
      this.renderCheckoutSummary();
    }
  }

  closeCheckoutModal() {
    const modal = document.getElementById("checkout-modal");
    if (modal) modal.classList.remove("active");
  }

  renderCheckoutSummary() {
    const container = document.getElementById("checkout-items-summary");
    if (!container) return;

    const cart = window.auraStore.getCart();
    const totals = window.auraStore.getCartTotals();

    container.innerHTML = cart.map(it => `
      <div style="display:flex; justify-content:space-between; font-size:0.85rem; margin-bottom:8px;">
        <span>${it.quantity}x ${it.name} (${it.size})</span>
        <strong>₹${(it.price * it.quantity).toLocaleString("en-IN")}</strong>
      </div>
    `).join("");

    document.getElementById("chk-subtotal").innerText = `₹${totals.subtotal.toLocaleString("en-IN")}`;
    document.getElementById("chk-discount").innerText = totals.discount > 0 ? `-₹${totals.discount.toLocaleString("en-IN")}` : "-₹0";
    document.getElementById("chk-shipping").innerText = totals.delivery === 0 ? "FREE" : `₹${totals.delivery}`;
    document.getElementById("chk-total").innerText = `₹${totals.total.toLocaleString("en-IN")}`;
  }

  switchPaymentMethod(method) {
    const upiBox = document.getElementById("payment-upi-details");
    const cardBox = document.getElementById("payment-card-details");
    const codBox = document.getElementById("payment-cod-details");

    if (upiBox) upiBox.style.display = method === "upi" ? "block" : "none";
    if (cardBox) cardBox.style.display = method === "card" ? "block" : "none";
    if (codBox) codBox.style.display = method === "cod" ? "block" : "none";
  }

  async handlePlaceOrder(e) {
    e.preventDefault();

    const name = document.getElementById("chk-name").value.trim();
    const email = document.getElementById("chk-email").value.trim();
    const phone = document.getElementById("chk-phone").value.trim();
    const address = document.getElementById("chk-address").value.trim();
    const city = document.getElementById("chk-city").value.trim();
    const state = document.getElementById("chk-state").value.trim();
    const pincode = document.getElementById("chk-pincode").value.trim();

    const activePaymentTab = document.querySelector(".payment-tab.active");
    const paymentMethod = activePaymentTab ? activePaymentTab.innerText.trim() : "UPI (Simulated)";

    const submitBtn = document.getElementById("chk-submit-btn");
    submitBtn.innerHTML = `<i data-lucide="loader-2" class="spin"></i> Securing Order...`;
    submitBtn.disabled = true;

    try {
      let order = null;
      if (window.auraAPI) {
        order = await window.auraAPI.createOrder(
          { name, email, phone, address, city, state, pincode },
          paymentMethod
        );
      }
      if (!order) {
        order = window.auraStore.createOrder(
          { name, email, phone, address, city, state, pincode },
          paymentMethod
        );
      }

      submitBtn.innerHTML = `Place Order`;
      submitBtn.disabled = false;

      this.closeCheckoutModal();
      this.showOrderSuccessModal(order);

      // Trigger Confetti
      if (typeof confetti === "function") {
        confetti({
          particleCount: 120,
          spread: 70,
          origin: { y: 0.6 }
        });
      }
    } catch (err) {
      submitBtn.innerHTML = `Place Order`;
      submitBtn.disabled = false;
      const order = window.auraStore.createOrder(
        { name, email, phone, address, city, state, pincode },
        paymentMethod
      );
      this.closeCheckoutModal();
      this.showOrderSuccessModal(order);
    }
  }

  showOrderSuccessModal(order) {
    const modal = document.getElementById("order-success-modal");
    if (!modal || !order) return;

    document.getElementById("success-order-id").innerText = order.orderId;
    document.getElementById("success-customer-name").innerText = order.customer.name;
    document.getElementById("success-amount").innerText = `₹${order.total.toLocaleString("en-IN")}`;
    document.getElementById("success-payment").innerText = order.paymentMethod;

    modal.classList.add("active");
  }

  closeOrderSuccessModal() {
    const modal = document.getElementById("order-success-modal");
    if (modal) modal.classList.remove("active");
  }

  // --- SIZE GUIDE MODAL ---
  toggleSizeGuideModal(open) {
    const modal = document.getElementById("size-guide-modal");
    if (modal) modal.classList.toggle("active", open);
  }

  // --- HEADER COUNTERS ---
  updateHeaderBadges() {
    const cartCount = window.auraStore.getCartCount();
    const wishlistCount = window.auraStore.getWishlistCount();

    document.querySelectorAll(".cart-badge-count").forEach(el => {
      el.innerText = cartCount;
      el.style.display = cartCount > 0 ? "flex" : "none";
    });

    document.querySelectorAll(".wishlist-badge-count").forEach(el => {
      el.innerText = wishlistCount;
      el.style.display = wishlistCount > 0 ? "flex" : "none";
    });
  }

  // --- TOAST NOTIFICATIONS ---
  showToast(message, type = "") {
    const container = document.getElementById("toast-container");
    if (!container) return;

    const toast = document.createElement("div");
    toast.className = `toast ${type}`;
    toast.innerHTML = `<span>${message}</span>`;
    container.appendChild(toast);

    setTimeout(() => toast.classList.add("show"), 20);

    setTimeout(() => {
      toast.classList.remove("show");
      setTimeout(() => toast.remove(), 400);
    }, 3600);
  }
}

// Global App Instance
window.addEventListener("DOMContentLoaded", () => {
  window.auraApp = new AuraApp();
});
