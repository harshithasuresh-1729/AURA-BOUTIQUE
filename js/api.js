/**
 * AURA BOUTIQUE - API Service Layer
 * Bridges Frontend to Python Flask Backend & SQLite Database with zero-friction Offline Fallback
 */

class AuraAPI {
  constructor() {
    // Automatically detect host port (default 5000)
    this.baseUrl = window.location.port === "5000" 
      ? window.location.origin 
      : "http://127.0.0.1:5000";
    
    this.isBackendOnline = false;
    this.sessionId = this.getOrCreateSessionId();
    this.checkHealth();
  }

  getOrCreateSessionId() {
    let sid = sessionStorage.getItem("aura_session_id");
    if (!sid) {
      sid = "sess_" + Math.random().toString(36).substring(2, 10) + "_" + Date.now();
      sessionStorage.setItem("aura_session_id", sid);
    }
    return sid;
  }

  async checkHealth() {
    try {
      const res = await fetch(`${this.baseUrl}/api/health`, { method: "GET", cache: "no-store" });
      if (res.ok) {
        const data = await res.json();
        this.isBackendOnline = true;
        this.updateBackendStatusBadge(true, data.mode);
        return true;
      }
    } catch (e) {
      this.isBackendOnline = false;
      this.updateBackendStatusBadge(false, "Offline (Local Demo Fallback Active)");
      return false;
    }
  }

  updateBackendStatusBadge(online, text) {
    const badge = document.getElementById("admin-backend-status-pill");
    if (badge) {
      if (online) {
        badge.innerHTML = `<span style="width:8px; height:8px; border-radius:50%; background-color:#2ECC71;"></span><span>${text || 'Live ML Backend Connected'}</span>`;
        badge.className = "admin-status-pill online";
      } else {
        badge.innerHTML = `<span style="width:8px; height:8px; border-radius:50%; background-color:#E67E22;"></span><span>${text || 'Offline (Local Demo Fallback)'}</span>`;
        badge.className = "admin-status-pill offline";
      }
    }
  }

  // --- GENERIC HTTP REQUEST HELPER WITH TIMEOUT & FALLBACK ---
  async request(endpoint, options = {}, fallbackData = null) {
    const url = `${this.baseUrl}${endpoint}`;
    try {
      const controller = new AbortController();
      const timeoutId = setTimeout(() => controller.abort(), 8000);

      const response = await fetch(url, {
        ...options,
        signal: controller.signal,
        headers: {
          "Content-Type": "application/json",
          ...(options.headers || {})
        }
      });
      clearTimeout(timeoutId);

      if (!response.ok) {
        throw new Error(`HTTP Error: ${response.status}`);
      }

      this.isBackendOnline = true;
      return await response.json();
    } catch (err) {
      console.warn(`[AURA API] ${endpoint} unreachable or errored:`, err.message, "Using fallback.");
      this.isBackendOnline = false;
      return fallbackData !== null ? fallbackData : { success: false, offlineFallback: true, error: err.message };
    }
  }

  // --- 1. BEHAVIOR EVENT TRACKING (PHASE 3) ---
  trackEvent(eventType, details = {}) {
    const payload = {
      session_id: this.sessionId,
      customer_id: details.customer_id || null,
      event_type: eventType,
      product_id: details.product_id || null,
      category: details.category || null,
      device: navigator.userAgent.includes("Mobile") ? "Mobile" : "Desktop",
      metadata: details.metadata || {},
      timestamp: new Date().toISOString()
    };

    // Fire and forget, never block UI
    fetch(`${this.baseUrl}/api/events`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    }).catch(() => {
      // Offline fallback: event noted locally in session
    });
  }

  // --- 2. PRODUCTS ---
  async getProducts() {
    const res = await this.request("/api/products", { method: "GET" }, { products: window.AURA_DATA.products });
    return res.products || window.AURA_DATA.products;
  }

  async addProduct(productData) {
    if (this.isBackendOnline) {
      const res = await this.request("/api/products", {
        method: "POST",
        body: JSON.stringify(productData)
      });
      if (res && res.success) return res;
    }
    // Local fallback
    return window.auraStore.addProduct(productData);
  }

  async updateProduct(id, productData) {
    if (this.isBackendOnline) {
      await this.request(`/api/products/${id}`, {
        method: "PUT",
        body: JSON.stringify(productData)
      });
    }
    window.auraStore.updateProduct(id, productData);
  }

  async deleteProduct(id) {
    if (this.isBackendOnline) {
      await this.request(`/api/products/${id}`, { method: "DELETE" });
    }
    window.auraStore.deleteProduct(id);
  }

  // --- 3. CUSTOMERS ---
  async getCustomers() {
    const res = await this.request("/api/customers", { method: "GET" }, { customers: window.AURA_DATA.customers });
    return res.customers || window.AURA_DATA.customers;
  }

  async getCustomerDetail(customerId) {
    return await this.request(`/api/customers/${customerId}`, { method: "GET" }, null);
  }

  // --- 4. ORDERS ---
  async getOrders() {
    const res = await this.request("/api/orders", { method: "GET" }, { orders: window.auraStore.getOrders() });
    return res.orders || window.auraStore.getOrders();
  }

  async createOrder(customerDetails, paymentMethod) {
    const cart = window.auraStore.getCart();
    const totals = window.auraStore.getCartTotals();
    const randomIdSuffix = Math.floor(10000 + Math.random() * 90000);
    const orderId = `AURA-2026-${randomIdSuffix}`;

    const orderPayload = {
      orderId: orderId,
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
      paymentMethod: paymentMethod || "UPI (Google Pay)"
    };

    if (this.isBackendOnline) {
      const res = await this.request("/api/orders", {
        method: "POST",
        body: JSON.stringify(orderPayload)
      });
      if (res && res.success) {
        // Also save to local store
        window.auraStore.clearCart();
        window.auraStore.removeCoupon();
        return res.order;
      }
    }

    // Fallback to local store order creation
    return window.auraStore.createOrder(customerDetails, paymentMethod);
  }

  async updateOrderStatus(orderId, newStatus) {
    if (this.isBackendOnline) {
      await this.request(`/api/orders/${orderId}/status`, {
        method: "PUT",
        body: JSON.stringify({ status: newStatus })
      });
    }
    window.auraStore.updateOrderStatus(orderId, newStatus);
  }

  // --- 5. MARKETING ANALYTICS ---
  async getAnalyticsKPIs() {
    const fallback = { kpis: window.AURA_DATA.marketingKPIs };
    const res = await this.request("/api/analytics", { method: "GET" }, fallback);
    return res.kpis || window.AURA_DATA.marketingKPIs;
  }

  async getFunnelData() {
    const fallback = {
      funnel: {
        labels: ["Catalog Views", "Product Details", "Add to Cart", "Checkout Started", "Orders Completed"],
        counts: [48350, 22100, 3420, 1280, 842],
        stages: [
          { stage: "Catalog Views", count: 48350, percentage: 100, dropOff: 0 },
          { stage: "Product Details", count: 22100, percentage: 45.7, dropOff: 54.3 },
          { stage: "Add to Cart", count: 3420, percentage: 15.5, dropOff: 84.5 },
          { stage: "Checkout Started", count: 1280, percentage: 37.4, dropOff: 62.6 },
          { stage: "Orders Completed", count: 842, percentage: 65.8, dropOff: 34.2 }
        ]
      }
    };
    const res = await this.request("/api/analytics/funnel", { method: "GET" }, fallback);
    return res.funnel || fallback.funnel;
  }

  async getChartsData() {
    const fallback = { charts: window.AURA_DATA.chartsData };
    const res = await this.request("/api/analytics/charts", { method: "GET" }, fallback);
    return res.charts || window.AURA_DATA.chartsData;
  }

  async getProductAnalytics() {
    const res = await this.request("/api/analytics/products", { method: "GET" }, { products: [] });
    return res.products || [];
  }

  async getCartAbandonment() {
    const res = await this.request("/api/analytics/cart-abandonment", { method: "GET" }, { cartAbandonment: null });
    return res.cartAbandonment;
  }

  async getRecommendedActions() {
    const fallback = { actions: window.AURA_DATA ? window.AURA_DATA.recommendedActions : [] };
    const res = await this.request("/api/analytics/recommended-actions", { method: "GET" }, fallback);
    return res.actions || (window.AURA_DATA ? window.AURA_DATA.recommendedActions : []);
  }

  // --- 6. CUSTOMER SEGMENTATION ML ---
  async getSegments() {
    return await this.request("/api/segments", { method: "GET" }, { segments: [], modelStatus: null });
  }

  async trainSegments() {
    return await this.request("/api/segments/train", { method: "POST" }, { success: false, error: "Backend offline" });
  }

  // --- 7. PERSONALIZED RECOMMENDATIONS & CHATBOT ---
  async getRecommendations(customerId = null, limit = 4) {
    const endpoint = customerId 
      ? `/api/recommendations/${customerId}?limit=${limit}` 
      : `/api/recommendations?session_id=${this.sessionId}&limit=${limit}`;
    const res = await this.request(endpoint, { method: "GET" }, { recommendations: [] });
    return res.recommendations || [];
  }

  async sendChatbotQuery(query, customerId = null) {
    if (this.isBackendOnline) {
      const res = await this.request("/api/chatbot", {
        method: "POST",
        body: JSON.stringify({
          query: query,
          customer_id: customerId,
          session_id: this.sessionId
        })
      });
      if (res && res.success) return res;
    }
    // Fallback to local rule-based stylist
    if (window.auraAssistant) {
      const fallback = window.auraAssistant.generateStylistResponse(query);
      return {
        reply: fallback.text,
        productIds: fallback.productIds,
        timestamp: fallback.time,
        offlineFallback: true
      };
    }
    return null;
  }

  // --- 8. AI CONTENT GENERATION ---
  async generateContent(params) {
    if (this.isBackendOnline) {
      const res = await this.request("/api/marketing/generate-content", {
        method: "POST",
        body: JSON.stringify(params)
      });
      if (res && res.success) return res.content;
    }
    // Fallback to local synthesizer
    if (window.auraContentGen) {
      const local = window.auraContentGen.synthesizeCopy(params);
      local.engine_used = "Deterministic SME Boutique Engine (Local Fallback)";
      return local;
    }
    return null;
  }

  // --- 9. CAMPAIGNS ---
  async getCampaigns() {
    const res = await this.request("/api/campaigns", { method: "GET" }, { campaigns: [] });
    return res.campaigns || [];
  }

  async createCampaign(campaignData) {
    return await this.request("/api/campaigns", {
      method: "POST",
      body: JSON.stringify(campaignData)
    });
  }

  async getChannelIntegrations() {
    return await this.request("/api/marketing/channels", { method: "GET" }, { channels: {} });
  }

  // --- 10. AI INSIGHTS ---
  async getAIInsights() {
    const fallback = { insights: window.AURA_DATA.aiInsights };
    const res = await this.request("/api/marketing/insights", { method: "GET" }, fallback);
    return res.insights || window.AURA_DATA.aiInsights;
  }
}

// Global API instance
window.auraAPI = new AuraAPI();
