/**
 * AURA Style Assistant - AI Chatbot Engine
 * Features: Natural Language Stylist, Occasion-based Recommendation, Clickable Product Cards
 * Integrated with Backend Recommendation Engine & Offline Fallback
 */

class AuraAIAssistant {
  constructor() {
    this.isOpen = false;
    this.messages = [];
    this.init();
  }

  init() {
    this.cacheDOM();
    this.bindEvents();
    this.loadInitialGreeting();
  }

  cacheDOM() {
    this.launcherBtn = document.getElementById("ai-launcher-btn");
    this.chatWindow = document.getElementById("ai-chat-window");
    this.closeBtn = document.getElementById("ai-chat-close");
    this.chatBody = document.getElementById("ai-chat-body");
    this.chatInput = document.getElementById("ai-chat-input");
    this.sendBtn = document.getElementById("ai-send-btn");
    this.chipsContainer = document.getElementById("ai-quick-chips");
  }

  bindEvents() {
    if (this.launcherBtn) {
      this.launcherBtn.addEventListener("click", () => this.toggleChat());
    }
    if (this.closeBtn) {
      this.closeBtn.addEventListener("click", () => this.toggleChat(false));
    }
    if (this.sendBtn && this.chatInput) {
      this.sendBtn.addEventListener("click", () => this.handleSendMessage());
      this.chatInput.addEventListener("keypress", (e) => {
        if (e.key === "Enter") this.handleSendMessage();
      });
    }
    if (this.chipsContainer) {
      this.chipsContainer.addEventListener("click", (e) => {
        const chip = e.target.closest(".ai-chip");
        if (chip) {
          const prompt = chip.getAttribute("data-prompt") || chip.innerText;
          this.sendUserMessage(prompt);
        }
      });
    }
  }

  toggleChat(forceState = null) {
    this.isOpen = forceState !== null ? forceState : !this.isOpen;
    if (this.chatWindow) {
      this.chatWindow.classList.toggle("active", this.isOpen);
      if (this.isOpen && this.chatInput) {
        setTimeout(() => this.chatInput.focus(), 300);
      }
    }
  }

  loadInitialGreeting() {
    const greeting = {
      sender: "bot",
      text: "Namaste & Welcome to AURA BOUTIQUE! ✨ I am your personal **AURA Style Assistant**, powered by our AI Recommendation Engine. How may I assist your style journey today? Looking for a wedding ensemble, chic office kurtis, or personalized recommendations based on your taste?",
      productIds: ["prod-3", "prod-1"],
      time: this.getCurrentTime()
    };
    this.messages.push(greeting);
    this.renderMessage(greeting);
  }

  handleSendMessage() {
    const text = this.chatInput.value.trim();
    if (!text) return;
    this.chatInput.value = "";
    this.sendUserMessage(text);
  }

  async sendUserMessage(text) {
    const userMsg = {
      sender: "user",
      text: text,
      time: this.getCurrentTime()
    };
    this.messages.push(userMsg);
    this.renderMessage(userMsg);
    this.scrollToBottom();

    // 1. Telemetry Event Tracking (Phase 3)
    if (window.auraAPI) {
      window.auraAPI.trackEvent("chatbot_query", {
        metadata: { query: text }
      });
    }

    // 2. Show typing indicator
    this.showTypingIndicator();

    try {
      // 3. Connect to Backend Recommendation Engine (Phase 5)
      let botResponse = null;
      if (window.auraAPI && window.auraAPI.isBackendOnline) {
        const apiRes = await window.auraAPI.sendChatbotQuery(text);
        if (apiRes && apiRes.reply) {
          botResponse = {
            sender: "bot",
            text: apiRes.reply,
            productIds: apiRes.productIds || [],
            productCards: apiRes.productCards || [],
            time: apiRes.timestamp || this.getCurrentTime()
          };
        }
      }

      // 4. Graceful Fallback if offline
      if (!botResponse) {
        botResponse = this.generateStylistResponse(text);
      }

      this.hideTypingIndicator();
      this.messages.push(botResponse);
      this.renderMessage(botResponse);
      this.scrollToBottom();
    } catch (e) {
      this.hideTypingIndicator();
      const fallback = this.generateStylistResponse(text);
      this.messages.push(fallback);
      this.renderMessage(fallback);
      this.scrollToBottom();
    }
  }

  generateStylistResponse(input) {
    const query = input.toLowerCase();
    let replyText = "";
    let productIds = [];

    if (query.includes("wedding") || query.includes("marriage") || query.includes("sangeet") || query.includes("reception")) {
      replyText = "For a wedding or festive celebration, our **Pearl Elegance Saree** in pure tissue organza is an absolute showstopper. It pairs sublimely with our **Heritage Kundan Minaudière** clutch and soft champagne heels for timeless royalty!";
      productIds = ["prod-3", "prod-9", "prod-7"];
    } else if (query.includes("kurti") || query.includes("anarkali") || query.includes("office") || query.includes("work")) {
      replyText = "For chic everyday elegance or comfortable office wear, I highly recommend our **Rose Embroidered Kurti** in breathable Chanderi silk blend, or our hand-embroidered **Ivory Chikankari Anarkali**. Pair with straight cigarette pants!";
      productIds = ["prod-1", "prod-8"];
    } else if (query.includes("dress") || query.includes("dinner") || query.includes("brunch") || query.includes("party")) {
      replyText = "For a breezy brunch or elegant dinner soirée, the **Midnight Floral Dress** or **Pastel Sage Wrap Dress** offer graceful drape and feminine movement without feeling heavy.";
      productIds = ["prod-2", "prod-10"];
    } else if (query.includes("coord") || query.includes("co-ord") || query.includes("set") || query.includes("trouser")) {
      replyText = "Our **Blush Co-ord Set** and **Terracotta Linen Set** represent contemporary boutique minimalism at its finest. Effortless, breathable, and designed for versatile day-to-night styling!";
      productIds = ["prod-4", "prod-11"];
    } else if (query.includes("abaya") || query.includes("hijab") || query.includes("modest")) {
      replyText = "For modest luxury, explore our **Classic Black Abaya** tailored in premium Korean Nida, paired with our feather-light **Soft Beige Modal Hijab** that stays comfortably in place all day.";
      productIds = ["prod-5", "prod-6"];
    } else if (query.includes("size") || query.includes("fit") || query.includes("measurement")) {
      replyText = "Our silhouettes are tailored with comfortable boutique ease (sizes XS to XXL). You can click 'Size Guide' on any product details page to view our exact measurement chart in inches and centimeters!";
      productIds = ["prod-1"];
    } else if (query.includes("discount") || query.includes("offer") || query.includes("coupon") || query.includes("sale")) {
      replyText = "We currently have a special season welcome privilege! Use code **AURA15** at checkout for a flat 15% discount across all curated boutique styles. Plus, enjoy complimentary shipping on orders over ₹999.";
      productIds = ["prod-3", "prod-4"];
    } else if (query.includes("accessory") || query.includes("accessories") || query.includes("jewel") || query.includes("bag")) {
      replyText = "The right accessory transforms an outfit! Try pairing ethnic drapes with our **Artisan Filigree Choker Set** or complete your evening look with the **Heritage Kundan Minaudière**.";
      productIds = ["prod-9", "prod-12"];
    } else {
      replyText = "That sounds lovely! At AURA BOUTIQUE, our AI engine harmonizes timeless handcrafted aesthetics with contemporary silhouettes. Here are our top curated signature pieces you might adore:";
      productIds = ["prod-1", "prod-3"];
    }

    return {
      sender: "bot",
      text: replyText,
      productIds: productIds,
      time: this.getCurrentTime()
    };
  }

  renderMessage(msg) {
    if (!this.chatBody) return;

    const msgEl = document.createElement("div");
    msgEl.className = `ai-message ${msg.sender}`;

    let html = `
      <div class="ai-bubble">
        <div class="ai-bubble-text">${this.formatMarkdown(msg.text)}</div>
    `;

    // Render clickable product cards inside the bot bubble
    const itemsToRender = msg.productCards && msg.productCards.length > 0 
      ? msg.productCards 
      : (msg.productIds || []).map(id => window.auraStore ? window.auraStore.getProductById(id) : null).filter(Boolean);

    if (itemsToRender && itemsToRender.length > 0) {
      itemsToRender.forEach(prod => {
        const img = prod.image || (prod.images ? prod.images[0] : "");
        const price = prod.price ? prod.price.toLocaleString("en-IN") : "";
        html += `
          <div class="ai-product-card" data-product-id="${prod.id}">
            <img src="${img}" alt="${prod.name}">
            <div class="ai-product-info">
              <div>
                <h5 class="ai-product-title">${prod.name}</h5>
                <span class="ai-product-price">₹${price}</span>
              </div>
              <div class="ai-product-actions">
                <button class="ai-card-btn btn-secondary quick-view-btn" onclick="window.auraApp.openProductModal('${prod.id}')">View</button>
                <button class="ai-card-btn btn-primary quick-add-btn" onclick="window.auraApp.quickAddToCart('${prod.id}')">Add</button>
              </div>
            </div>
          </div>
        `;
      });
    }

    html += `
        <div class="ai-bubble-meta">${msg.time}</div>
      </div>
    `;

    msgEl.innerHTML = html;
    this.chatBody.appendChild(msgEl);
  }

  showTypingIndicator() {
    if (!this.chatBody) return;
    const typing = document.createElement("div");
    typing.id = "ai-typing-indicator";
    typing.className = "ai-typing";
    typing.innerHTML = `
      <div class="ai-typing-dot"></div>
      <div class="ai-typing-dot"></div>
      <div class="ai-typing-dot"></div>
    `;
    this.chatBody.appendChild(typing);
    this.scrollToBottom();
  }

  hideTypingIndicator() {
    const typing = document.getElementById("ai-typing-indicator");
    if (typing) typing.remove();
  }

  scrollToBottom() {
    if (this.chatBody) {
      this.chatBody.scrollTop = this.chatBody.scrollHeight;
    }
  }

  formatMarkdown(text) {
    return text
      .replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>")
      .replace(/\n/g, "<br>");
  }

  getCurrentTime() {
    const now = new Date();
    return now.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
  }
}

// Instantiate on window load
window.addEventListener("DOMContentLoaded", () => {
  window.auraAssistant = new AuraAIAssistant();
});
