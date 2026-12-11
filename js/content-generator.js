/**
 * AURA BOUTIQUE - AI Content Generator Controller
 * Generates marketing captions, ads, hashtags, and CTAs tailored for boutique SMEs
 * Connected to Backend Content Engine with Multi-Channel Output & Copy Actions
 */

class AuraContentGenerator {
  constructor() {
    this.init();
  }

  init() {
    this.bindEvents();
    this.populateProductSelect();
  }

  populateProductSelect() {
    const select = document.getElementById("ai-gen-product-select");
    if (!select) return;

    const products = window.auraStore ? window.auraStore.getProducts() : window.AURA_DATA.products;
    select.innerHTML = '<option value="">-- Or pick from existing boutique catalog --</option>' +
      products.map(p => `<option value="${p.id}">${p.name} (₹${p.price})</option>`).join("");

    const setProductDetails = (prodId) => {
      const prod = window.auraStore ? window.auraStore.getProductById(prodId) : products.find(p => p.id === prodId);
      if (prod) {
        const nameInput = document.getElementById("ai-gen-product-name");
        const descInput = document.getElementById("ai-gen-description");
        if (nameInput) nameInput.value = prod.name;
        if (descInput) descInput.value = `${prod.description} Fabric: ${prod.fabric}. Price: ₹${prod.price}.`;
      }
    };

    select.addEventListener("change", (e) => {
      const prodId = e.target.value;
      if (prodId) setProductDetails(prodId);
    });

    // Auto-populate default selection so section is NEVER empty on initial visit
    if (products && products.length > 0) {
      const defaultProd = products[0];
      select.value = defaultProd.id;
      setProductDetails(defaultProd.id);

      const initialResult = this.synthesizeCopy({
        product_name: defaultProd.name,
        description: defaultProd.description,
        audience: "Young Professionals & Gen Z",
        platform: "Instagram",
        tone: "Luxury & Poetic"
      });
      initialResult.engine_used = "Deterministic SME Boutique Engine (Local)";
      this.displayResults(initialResult);
    }
  }

  bindEvents() {
    const form = document.getElementById("ai-content-generator-form");
    if (form) {
      form.addEventListener("submit", (e) => this.handleGenerate(e));
    }
  }

  async handleGenerate(e) {
    e.preventDefault();

    const productName = document.getElementById("ai-gen-product-name").value.trim() || "Aura Boutique Ensemble";
    const description = document.getElementById("ai-gen-description").value.trim();
    const audience = document.getElementById("ai-gen-audience").value;
    const platform = document.getElementById("ai-gen-platform").value;
    const tone = document.getElementById("ai-gen-tone").value;

    const submitBtn = document.getElementById("ai-gen-submit-btn");
    const originalText = submitBtn.innerHTML;
    submitBtn.innerHTML = `<i data-lucide="loader-2" class="spin"></i> AI Crafting Copy...`;
    submitBtn.disabled = true;

    const payload = {
      product_name: productName,
      description: description,
      audience: audience,
      platform: platform,
      tone: tone,
      objective: "Boutique Sales & Conversions",
      segment: audience.includes("Gen Z") ? "Young Professionals" : "Patrons",
      offer: "Flat 15% OFF with code AURA15"
    };

    try {
      let result = null;
      if (window.auraAPI) {
        result = await window.auraAPI.generateContent(payload);
      }
      if (!result) {
        result = this.synthesizeCopy(payload);
        result.engine_used = "Deterministic SME Boutique Engine (Local)";
      }

      submitBtn.innerHTML = originalText;
      submitBtn.disabled = false;
      if (window.lucide) window.lucide.createIcons();

      this.displayResults(result);
      if (window.auraApp) {
        window.auraApp.showToast(`✨ Generated via ${result.engine_used || 'Local Engine'}!`, "toast-success");
      }
    } catch (err) {
      submitBtn.innerHTML = originalText;
      submitBtn.disabled = false;
      const local = this.synthesizeCopy(payload);
      this.displayResults(local);
    }
  }

  synthesizeCopy({ product_name, description, audience, platform, tone }) {
    const pName = product_name || "Aura Boutique Ensemble";
    let caption = "";
    let adCopy = "";
    let hashtags = "";
    let cta = "";

    if (platform === "Instagram") {
      caption = `“Elegance that speaks for itself ✨ Discover ${pName}, thoughtfully curated to make every moment feel extraordinary.\n\nCrafted for ${audience.toLowerCase()} who value effortless poise, pure textures, and timeless silhouettes. Whether attending a soiree or elevating your daily repertoire, let your style tell a story.”`;
      adCopy = `✨ Elevate Your Wardrobe | Introducing ${pName}. Handcrafted boutique grace designed for ${audience}. Enjoy Flat 15% OFF with code AURA15 + Free Pan-India Shipping.`;
      hashtags = `#AuraBoutique #BoutiqueFashion #${pName.replace(/\s+/g, '')} #IndianFashion #HandcraftedLuxury #FestiveWear #EthnicStyle #ChicWardrobe #BengaluruBoutique #TimelessElegance`;
      cta = `Tap link in bio to shop the limited drop. Use code: AURA15`;
    } else if (platform === "WhatsApp") {
      caption = `✨ *Exclusive Boutique Preview: ${pName}* ✨\n\nDear Valued Patron,\n\nWe are delighted to unveil ${pName} at AURA BOUTIQUE.\n\n💎 *Highlights*: ${description ? description.slice(0, 80) + '...' : 'Premium artisanal handcrafting'}\n🌸 *Curated for*: ${audience}\n🏷️ *Special Welcome Privilege*: Enjoy 15% OFF with coupon *AURA15*.\n\nReply directly to this message to reserve your bespoke size or schedule styling guidance with our concierge!`;
      adCopy = `✨ *AURA BOUTIQUE Direct Dispatch*\n${pName} is now in stock. Tap below to view high-res videos and place your order directly.`;
      hashtags = `#AuraBoutiqueVIP #ExclusiveDrop`;
      cta = `Reply "YES" to order now or request a video consultation.`;
    } else if (platform === "Facebook") {
      caption = `Step into sophisticated elegance with ${pName} from AURA BOUTIQUE. Designed with feminine grace for ${audience}, this signature piece blends timeless artisanal embroidery with contemporary comfort. Handcrafted in limited batches.`;
      adCopy = `Discover Boutique Luxury at AURA BOUTIQUE. Shop ${pName} today and receive Flat 15% OFF with promo code AURA15. Free shipping on orders over ₹999.`;
      hashtags = `#AuraBoutique #FashionForWomen #EthnicWear #ContemporaryClassics #ShopBoutique`;
      cta = `Shop Now on auraboutique.in`;
    } else { // Google Ads
      caption = `AURA BOUTIQUE | ${pName} | Pure Luxury Fashion. Handcrafted silhouettes designed for ${audience}. Flat 15% Off with code AURA15. Fast Pan-India Delivery.`;
      adCopy = `Looking for ${pName}? Discover hand-curated designs, exquisite fabrics, and bespoke tailoring at AURA BOUTIQUE. Free shipping over ₹999.`;
      hashtags = `#AuraBoutique`;
      cta = `Shop Collection Online`;
    }

    return { caption, adCopy, hashtags, cta, engine_used: "Deterministic SME Boutique Engine (Local Fallback)" };
  }

  displayResults(data) {
    const resultsContainer = document.getElementById("ai-gen-results");
    if (!resultsContainer) return;

    resultsContainer.style.display = "block";
    const capEl = document.getElementById("res-caption-text");
    const adEl = document.getElementById("res-ad-text");
    const hashEl = document.getElementById("res-hashtags-text");
    const ctaEl = document.getElementById("res-cta-text");

    if (capEl) capEl.innerText = data.caption || data.adCopy;
    if (adEl) adEl.innerText = data.adCopy || data.caption;
    if (hashEl) hashEl.innerText = data.hashtags || "#AuraBoutique";
    if (ctaEl) ctaEl.innerText = data.cta || "Shop Now on auraboutique.in";

    resultsContainer.scrollIntoView({ behavior: "smooth", block: "nearest" });
  }

  copyText(elementId) {
    const el = document.getElementById(elementId);
    if (!el) return;
    const text = el.innerText;
    navigator.clipboard.writeText(text).then(() => {
      if (window.auraApp) window.auraApp.showToast("Copied to clipboard! 📋", "toast-success");
    }).catch(() => {
      const tempInput = document.createElement("textarea");
      tempInput.value = text;
      document.body.appendChild(tempInput);
      tempInput.select();
      document.execCommand("copy");
      document.body.removeChild(tempInput);
      if (window.auraApp) window.auraApp.showToast("Copied to clipboard! 📋", "toast-success");
    });
  }
}

// Instantiate on window load
window.addEventListener("DOMContentLoaded", () => {
  window.auraContentGen = new AuraContentGenerator();
});
