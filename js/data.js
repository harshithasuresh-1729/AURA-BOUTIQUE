/**
 * AURA BOUTIQUE - Seed Data & Mock Database
 * Contains: Products, Collections, Marketing Analytics, AI Insights, Content Templates
 */

const AURA_DATA = {
  // Boutique Information
  boutique: {
    name: "AURA BOUTIQUE",
    tagline: "Elegance Designed for You",
    description: "Discover thoughtfully curated fashion pieces designed to make every moment feel special.",
    address: "42, Heritage Boulevard, Boutique Enclave, Indiranagar, Bengaluru, Karnataka 560038",
    phone: "+91 98765 43210",
    email: "concierge@auraboutique.in",
    whatsapp: "+91 98765 43210",
    instagram: "@auraboutique.official",
    facebook: "auraboutiquefashion",
    founded: 2021,
    currency: "₹"
  },

  // Collections (Categories)
  collections: [
    {
      id: "sarees",
      name: "Sarees",
      tagline: "Heritage Drapes & Silk Wonders",
      description: "Handwoven silks, organzas, and georgettes infused with delicate zari and timeless grace.",
      image: "https://images.unsplash.com/photo-1610030469983-98e550d6193c?auto=format&fit=crop&w=800&q=80",
      itemCount: 18
    },
    {
      id: "kurtis",
      name: "Kurtis",
      tagline: "Everyday Chic & Festive Linens",
      description: "Tailored silhouettes with fine handcrafted embroidery, breathable cottons, and chanderi silks.",
      image: "https://images.unsplash.com/photo-1583391733956-3750e0ff4e8b?auto=format&fit=crop&w=800&q=80",
      itemCount: 24
    },
    {
      id: "dresses",
      name: "Dresses",
      tagline: "Modern Feminine Silhouettes",
      description: "Flowing midis, romantic floral maxis, and contemporary evening wear for every soirée.",
      image: "https://images.unsplash.com/photo-1595777457583-95e059d581b8?auto=format&fit=crop&w=800&q=80",
      itemCount: 16
    },
    {
      id: "coord-sets",
      name: "Co-ord Sets",
      tagline: "Effortless Twinsets & Palazzos",
      description: "Monochrome pastels, printed blazers, and breezy coord outfits for boardroom to brunch.",
      image: "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?auto=format&fit=crop&w=800&q=80",
      itemCount: 14
    },
    {
      id: "hijabs",
      name: "Hijabs & Abayas",
      tagline: "Modest Luxury & Soft Georgettes",
      description: "Feather-light modal hijabs, textured crinkle wraps, and timeless embroidered abayas.",
      image: "https://images.unsplash.com/photo-1567401893414-76b7b1e5a7a5?auto=format&fit=crop&w=800&q=80",
      itemCount: 12
    },
    {
      id: "accessories",
      name: "Accessories",
      tagline: "Artisan Clutches & Gold Accents",
      description: "Hand-embossed potlis, minimalist jewelry, and silk stoles to elevate your boutique ensemble.",
      image: "https://images.unsplash.com/photo-1535632066927-ab7c9ab60908?auto=format&fit=crop&w=800&q=80",
      itemCount: 20
    }
  ],

  // Products Catalog (including the requested example items & rich attributes)
  products: [
    {
      id: "prod-1",
      name: "Rose Embroidered Kurti",
      category: "kurtis",
      price: 1299,
      originalPrice: 1699,
      rating: 4.8,
      reviewsCount: 42,
      isNew: true,
      isFeatured: true,
      colors: [
        { name: "Dusty Rose", hex: "#D4A3A3" },
        { name: "Ivory Cream", hex: "#F9F6F0" },
        { name: "Sage Green", hex: "#9EAA96" }
      ],
      sizes: ["XS", "S", "M", "L", "XL", "XXL"],
      description: "Delicately handcrafted Chanderi silk blend kurti featuring resham floral rose embroidery along the neckline and cuffs. Paired effortlessly with palazzo pants or straight linen trousers.",
      fabric: "Pure Chanderi Silk Blend",
      care: "Dry clean recommended. Gentle hand wash in cold water.",
      stock: 15,
      images: [
        "https://images.unsplash.com/photo-1583391733956-3750e0ff4e8b?auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1617627143750-d86bc21e42bb?auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1609357605129-26f69add5d6e?auto=format&fit=crop&w=800&q=80"
      ]
    },
    {
      id: "prod-2",
      name: "Midnight Floral Dress",
      category: "dresses",
      price: 1799,
      originalPrice: 2299,
      rating: 4.9,
      reviewsCount: 68,
      isNew: true,
      isFeatured: true,
      colors: [
        { name: "Midnight Navy", hex: "#1C2833" },
        { name: "Dark Plum", hex: "#4A235A" },
        { name: "Forest Green", hex: "#196F3D" }
      ],
      sizes: ["S", "M", "L", "XL"],
      description: "An ethereal tiered midi dress spun from premium georgette, speckled with micro-botanical floral motifs, ruffled bell sleeves, and a flattering cinch waist tie.",
      fabric: "Premium Crinkle Georgette with Butter Crepe Lining",
      care: "Machine wash cold with like colors; do not tumble dry.",
      stock: 22,
      images: [
        "https://images.unsplash.com/photo-1595777457583-95e059d581b8?auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1572804013309-59a88b7e92f1?auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1502716119720-b23a93e5fe1b?auto=format&fit=crop&w=800&q=80"
      ]
    },
    {
      id: "prod-3",
      name: "Pearl Elegance Saree",
      category: "sarees",
      price: 2499,
      originalPrice: 3299,
      rating: 5.0,
      reviewsCount: 94,
      isNew: true,
      isFeatured: true,
      colors: [
        { name: "Pearl White", hex: "#FAF9F6" },
        { name: "Soft Champagne", hex: "#F3E5AB" },
        { name: "Blush Pink", hex: "#FADBD8" }
      ],
      sizes: ["Free Size (6.3m with blouse)"],
      description: "A signature statement heirloom drape. Tissue organza saree woven with delicate champagne zari border and real freshwater micro-pearl detailing along the scalloped edges.",
      fabric: "Handcrafted Pure Tissue Organza",
      care: "Strictly dry clean only. Store wrapped in muslin cloth.",
      stock: 10,
      images: [
        "https://images.unsplash.com/photo-1610030469983-98e550d6193c?auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1617627143750-d86bc21e42bb?auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1609357605129-26f69add5d6e?auto=format&fit=crop&w=800&q=80"
      ]
    },
    {
      id: "prod-4",
      name: "Blush Co-ord Set",
      category: "coord-sets",
      price: 1599,
      originalPrice: 1999,
      rating: 4.7,
      reviewsCount: 37,
      isNew: true,
      isFeatured: true,
      colors: [
        { name: "Powder Blush", hex: "#F5CBA7" },
        { name: "Warm Almond", hex: "#EDBB99" },
        { name: "Lilac Mist", hex: "#D7BDE2" }
      ],
      sizes: ["XS", "S", "M", "L", "XL"],
      description: "Sophisticated modern minimalism meets ethnic poise. High-low hem tunic with matching tailored cropped culottes, finished with mother-of-pearl buttons.",
      fabric: "100% Linen-Cotton Slub",
      care: "Cold wash inside out. Warm iron while slightly damp.",
      stock: 18,
      images: [
        "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1509631179647-0177331693ae?auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1490481651871-ab68de25d43d?auto=format&fit=crop&w=800&q=80"
      ]
    },
    {
      id: "prod-5",
      name: "Classic Black Abaya",
      category: "hijabs",
      price: 1999,
      originalPrice: 2599,
      rating: 4.9,
      reviewsCount: 51,
      isNew: false,
      isFeatured: true,
      colors: [
        { name: "Noir Black", hex: "#17202A" },
        { name: "Deep Charcoal", hex: "#2C3E50" }
      ],
      sizes: ["S (52)", "M (54)", "L (56)", "XL (58)"],
      description: "A masterclass in modest couture. Korean Nida fabric crafted into a flowy A-line front-open abaya with intricate jet-black crystal embroidery along kimono sleeves.",
      fabric: "Premium Matte Korean Nida",
      care: "Hand wash in cool water with mild abaya shampoo.",
      stock: 14,
      images: [
        "https://images.unsplash.com/photo-1567401893414-76b7b1e5a7a5?auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1539109136881-3be0616acf4b?auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?auto=format&fit=crop&w=800&q=80"
      ]
    },
    {
      id: "prod-6",
      name: "Soft Beige Hijab",
      category: "hijabs",
      price: 499,
      originalPrice: 699,
      rating: 4.8,
      reviewsCount: 112,
      isNew: false,
      isFeatured: true,
      colors: [
        { name: "Soft Beige", hex: "#E5DCC5" },
        { name: "Dusty Taupe", hex: "#B3A598" },
        { name: "Mocha Cream", hex: "#C8B6A6" }
      ],
      sizes: ["Standard Maxi (180cm x 80cm)"],
      description: "Ultra-breathable premium modal hijab with clean stitched hem. Non-slip, feather-soft against skin, and drapes naturally without constant pinning.",
      fabric: "100% Bamboo-Modal Fiber",
      care: "Gentle cycle or hand wash; lay flat to dry in shade.",
      stock: 35,
      images: [
        "https://images.unsplash.com/photo-1584917865442-de89df76afd3?auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1567401893414-76b7b1e5a7a5?auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1535632066927-ab7c9ab60908?auto=format&fit=crop&w=800&q=80"
      ]
    },
    {
      id: "prod-7",
      name: "Gilded Zari Silk Saree",
      category: "sarees",
      price: 2899,
      originalPrice: 3899,
      rating: 4.9,
      reviewsCount: 78,
      isNew: true,
      isFeatured: false,
      colors: [
        { name: "Royal Emerald", hex: "#145A32" },
        { name: "Wine Red", hex: "#78281F" },
        { name: "Tuscan Gold", hex: "#B7950B" }
      ],
      sizes: ["Free Size (6.3m with blouse)"],
      description: "Artisanal Banarasi blend silk saree featuring intricate floral meenakari motifs on rich gold zari pallu. Ideal for weddings and royal celebrations.",
      fabric: "Banarasi Raw Silk Blend",
      care: "Dry clean only.",
      stock: 8,
      images: [
        "https://images.unsplash.com/photo-1617627143750-d86bc21e42bb?auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1610030469983-98e550d6193c?auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1609357605129-26f69add5d6e?auto=format&fit=crop&w=800&q=80"
      ]
    },
    {
      id: "prod-8",
      name: "Ivory Chikankari Anarkali",
      category: "kurtis",
      price: 2199,
      originalPrice: 2899,
      rating: 4.9,
      reviewsCount: 56,
      isNew: true,
      isFeatured: false,
      colors: [
        { name: "Ivory", hex: "#FDFEFE" },
        { name: "Peach Sherbet", hex: "#FAD7A0" }
      ],
      sizes: ["XS", "S", "M", "L", "XL"],
      description: "Authentic Lucknowi hand-embroidered shadow work on breezy mulmul cotton. Flares gracefully with 32 kalis and intricate ghaspatti stitch.",
      fabric: "Pure Mulmul Cotton",
      care: "Gentle dip wash in cold water.",
      stock: 12,
      images: [
        "https://images.unsplash.com/photo-1609357605129-26f69add5d6e?auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1583391733956-3750e0ff4e8b?auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1617627143750-d86bc21e42bb?auto=format&fit=crop&w=800&q=80"
      ]
    },
    {
      id: "prod-9",
      name: "Heritage Kundan Minaudière",
      category: "accessories",
      price: 1399,
      originalPrice: 1899,
      rating: 4.8,
      reviewsCount: 39,
      isNew: true,
      isFeatured: false,
      colors: [
        { name: "Antique Gold", hex: "#D4AF37" },
        { name: "Rose Gold", hex: "#B76E79" }
      ],
      sizes: ["One Size (7.5\" x 4.5\")"],
      description: "Handcrafted brass frame clutch embedded with faux uncut polki kundan stones, lined with plush velvet and equipped with a detachable delicate brass chain.",
      fabric: "Hand-engraved Brass & Velvet",
      care: "Wipe clean with a dry soft cloth.",
      stock: 16,
      images: [
        "https://images.unsplash.com/photo-1535632066927-ab7c9ab60908?auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1584917865442-de89df76afd3?auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1595777457583-95e059d581b8?auto=format&fit=crop&w=800&q=80"
      ]
    },
    {
      id: "prod-10",
      name: "Pastel Sage Wrap Dress",
      category: "dresses",
      price: 1699,
      originalPrice: 2199,
      rating: 4.7,
      reviewsCount: 29,
      isNew: false,
      isFeatured: false,
      colors: [
        { name: "Sage Green", hex: "#A9DFBF" },
        { name: "Dusty Coral", hex: "#EDBB99" }
      ],
      sizes: ["S", "M", "L", "XL"],
      description: "Chic Parisian style wrap dress with adjustable waist sash, flutter sleeves, and asymmetrical hemline tailored in fluid Japanese rayon.",
      fabric: "100% Breathable Rayon",
      care: "Cold machine wash. Hang dry in shade.",
      stock: 19,
      images: [
        "https://images.unsplash.com/photo-1572804013309-59a88b7e92f1?auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1595777457583-95e059d581b8?auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?auto=format&fit=crop&w=800&q=80"
      ]
    },
    {
      id: "prod-11",
      name: "Terracotta Linen Trouser Set",
      category: "coord-sets",
      price: 1899,
      originalPrice: 2399,
      rating: 4.8,
      reviewsCount: 34,
      isNew: true,
      isFeatured: false,
      colors: [
        { name: "Terracotta", hex: "#D35400" },
        { name: "Oatmeal Beige", hex: "#F5EEF8" }
      ],
      sizes: ["XS", "S", "M", "L", "XL"],
      description: "Structured collar boxy overshirt with high-waist pleated wide leg pants. A modern wardrobe essential designed for effortless day-to-night transitions.",
      fabric: "European Washed Linen",
      care: "Machine wash cold with mild detergent.",
      stock: 14,
      images: [
        "https://images.unsplash.com/photo-1509631179647-0177331693ae?auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1490481651871-ab68de25d43d?auto=format&fit=crop&w=800&q=80"
      ]
    },
    {
      id: "prod-12",
      name: "Artisan Filigree Choker Set",
      category: "accessories",
      price: 899,
      originalPrice: 1299,
      rating: 4.9,
      reviewsCount: 45,
      isNew: false,
      isFeatured: false,
      colors: [
        { name: "Matte Gold", hex: "#D4AC0D" },
        { name: "Silver Oxidized", hex: "#BDC3C7" }
      ],
      sizes: ["Adjustable Dori"],
      description: "Handcrafted temple filigree choker accompanied by matching drop jhumkas. 18k gold-tone micron plated with anti-tarnish protective lacquer.",
      fabric: "Eco-brass alloy with Gold Micron Polish",
      care: "Store away from moisture and perfume in an airtight pouch.",
      stock: 25,
      images: [
        "https://images.unsplash.com/photo-1535632066927-ab7c9ab60908?auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1584917865442-de89df76afd3?auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1610030469983-98e550d6193c?auto=format&fit=crop&w=800&q=80"
      ]
    }
  ],

  // AI Marketing Analytics & SME Metrics
  marketingKPIs: {
    totalVisitors: { value: 14820, change: "+18.4%", trend: "up" },
    productViews: { value: 48350, change: "+24.2%", trend: "up" },
    addToCart: { value: 3420, change: "+12.1%", trend: "up" },
    orders: { value: 842, change: "+15.8%", trend: "up" },
    conversionRate: { value: "5.68%", change: "+0.8%", trend: "up" },
    revenue: { value: 1428450, formatted: "₹14,28,450", change: "+22.5%", trend: "up" }
  },

  // Chart Historical Data
  chartsData: {
    weeklyVisitors: {
      labels: ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
      visitors: [1420, 1680, 1850, 2100, 2450, 3120, 2200],
      previousWeek: [1200, 1350, 1600, 1750, 2050, 2600, 1850]
    },
    funnelEngagement: {
      labels: ["Catalog Views", "Product Details", "Add to Cart", "Checkout Started", "Orders Completed"],
      counts: [48350, 22100, 3420, 1280, 842]
    },
    salesByCategory: {
      labels: ["Sarees", "Kurtis", "Dresses", "Co-ord Sets", "Hijabs & Abayas", "Accessories"],
      percentages: [32, 28, 16, 12, 7, 5]
    },
    socialMediaROI: {
      labels: ["Instagram Reels", "WhatsApp Catalog", "Facebook Ads", "Google Shopping", "Organic Word-of-Mouth"],
      conversionShare: [44, 26, 15, 10, 5],
      clicks: [18400, 11200, 6800, 4200, 2100]
    }
  },

  // AI Marketing Insights (as requested in specifications)
  aiInsights: [
    {
      id: "insight-1",
      badge: "High Engagement",
      title: "Kurtis Category Outperformance",
      summary: "Your Kurtis category is receiving high customer engagement.",
      detail: "Kurtis recorded 42% longer page dwell time and a 1.8x higher add-to-cart rate compared to average catalog items over the past 14 days.",
      impact: "High Potential",
      icon: "trending-up"
    },
    {
      id: "insight-2",
      badge: "Channel Velocity",
      title: "Instagram Visual Campaigns",
      summary: "Instagram campaigns are generating more product views.",
      detail: "Reels featuring fabric movement and styling tips delivered 62% of all new prospective buyer visits at 34% lower customer acquisition cost.",
      impact: "Top Traffic Driver",
      icon: "instagram"
    },
    {
      id: "insight-3",
      badge: "Timing Optimization",
      title: "Weekend Ethnic Shopping Spike",
      summary: "Consider promoting ethnic wear during weekends.",
      detail: "Weekend traffic shows a 78% surge in Saree and Anarkali searches between Friday 6:00 PM and Sunday 10:00 PM.",
      impact: "High ROI Opportunity",
      icon: "calendar"
    },
    {
      id: "insight-4",
      badge: "Demographic Trend",
      title: "Gen Z & Young Professional Affinity",
      summary: "Customers between 18–30 are showing higher engagement with your new arrivals.",
      detail: "Co-ord Sets and Floral Midi dresses have an 88% repeat view frequency among the 18–30 age segment on mobile devices.",
      impact: "Audience Expansion",
      icon: "users"
    }
  ],

  // Recommended Marketing Actions (Actionable cards with ROI prediction)
  recommendedActions: [
    {
      id: "action-1",
      title: "Promote New Arrivals on Instagram",
      category: "Social Media",
      predictedROI: "+24% Lift in Orders",
      confidence: "94% AI Confidence",
      description: "Auto-generate carousels of top-rated Rose Embroidered Kurti and Blush Co-ord Set with direct Instagram Shop tags.",
      status: "Ready to Launch",
      launched: false
    },
    {
      id: "action-2",
      title: "Create Short-Form Fashion Videos",
      category: "Content Strategy",
      predictedROI: "+35% Organic Reach",
      confidence: "91% AI Confidence",
      description: "Script 15-second '3 Ways to Style a Tissue Saree' and 'Office-to-Evening Co-ord' video concepts.",
      status: "Ready to Launch",
      launched: false
    },
    {
      id: "action-3",
      title: "Run Weekend Discount Campaigns",
      category: "Revenue Optimization",
      predictedROI: "+18% Weekend Revenue",
      confidence: "88% AI Confidence",
      description: "Schedule a targeted flash discount 'AURA15' valid from Friday 7 PM to Sunday midnight on Ethnic Collections.",
      status: "Automated",
      launched: true
    },
    {
      id: "action-4",
      title: "Deploy Customer Video Testimonials",
      category: "Social Proof",
      predictedROI: "+14% Conversion Lift",
      confidence: "86% AI Confidence",
      description: "Embed verified buyer review clips on the product details pages for Pearl Elegance Saree and Classic Abaya.",
      status: "Ready to Launch",
      launched: false
    },
    {
      id: "action-5",
      title: "Promote Festive & Wedding Collections",
      category: "Seasonal Growth",
      predictedROI: "+29% Average Order Value",
      confidence: "95% AI Confidence",
      description: "Bundle Pearl Sarees with Kundan Clutches into complete 'Wedding Guest' curated styling boxes.",
      status: "Ready to Launch",
      launched: false
    }
  ],

  // Pre-seeded Demo Orders
  orders: [
    {
      orderId: "AURA-2026-89421",
      date: "2026-09-20",
      customer: {
        name: "Ananya Deshmukh",
        email: "ananya.d@gmail.com",
        phone: "+91 98201 54823",
        address: "Flat 402, Magnolia Residency, Indiranagar, Bengaluru - 560038"
      },
      items: [
        { id: "prod-3", name: "Pearl Elegance Saree", price: 2499, quantity: 1, size: "Free Size", color: "Pearl White" },
        { id: "prod-9", name: "Heritage Kundan Minaudière", price: 1399, quantity: 1, size: "One Size", color: "Antique Gold" }
      ],
      subtotal: 3898,
      discount: 585,
      delivery: 0,
      total: 3313,
      paymentMethod: "UPI (Google Pay)",
      status: "Processing"
    },
    {
      orderId: "AURA-2026-89420",
      date: "2026-09-19",
      customer: {
        name: "Priyanka Sharma",
        email: "priyanka.s@outlook.com",
        phone: "+91 97405 66782",
        address: "18/B, Rosewood Heights, Koramangala 4th Block, Bengaluru - 560034"
      },
      items: [
        { id: "prod-1", name: "Rose Embroidered Kurti", price: 1299, quantity: 2, size: "M", color: "Dusty Rose" }
      ],
      subtotal: 2598,
      discount: 0,
      delivery: 0,
      total: 2598,
      paymentMethod: "Card (Visa)",
      status: "Shipped"
    },
    {
      orderId: "AURA-2026-89419",
      date: "2026-09-18",
      customer: {
        name: "Zainab Fatima",
        email: "zainab.fatima@gmail.com",
        phone: "+91 99800 12390",
        address: "73, Al-Noor Villa, Frazer Town, Bengaluru - 560005"
      },
      items: [
        { id: "prod-5", name: "Classic Black Abaya", price: 1999, quantity: 1, size: "M (54)", color: "Noir Black" },
        { id: "prod-6", name: "Soft Beige Hijab", price: 499, quantity: 2, size: "Standard Maxi", color: "Soft Beige" }
      ],
      subtotal: 2997,
      discount: 449,
      delivery: 0,
      total: 2548,
      paymentMethod: "Cash on Delivery",
      status: "Delivered"
    }
  ],

  // Customers Database
  customers: [
    {
      id: "cust-1",
      name: "Ananya Deshmukh",
      email: "ananya.d@gmail.com",
      phone: "+91 98201 54823",
      city: "Bengaluru",
      totalOrders: 3,
      totalSpend: "₹9,450",
      loyaltyTier: "Gold Member",
      preferredCategory: "Sarees"
    },
    {
      id: "cust-2",
      name: "Priyanka Sharma",
      email: "priyanka.s@outlook.com",
      phone: "+91 97405 66782",
      city: "Bengaluru",
      totalOrders: 2,
      totalSpend: "₹4,890",
      loyaltyTier: "Silver Member",
      preferredCategory: "Kurtis"
    },
    {
      id: "cust-3",
      name: "Zainab Fatima",
      email: "zainab.fatima@gmail.com",
      phone: "+91 99800 12390",
      city: "Bengaluru",
      totalOrders: 4,
      totalSpend: "₹8,200",
      loyaltyTier: "Gold Member",
      preferredCategory: "Hijabs & Abayas"
    },
    {
      id: "cust-4",
      name: "Meera Krishnan",
      email: "meera.k@gmail.com",
      phone: "+91 98450 33419",
      city: "Chennai",
      totalOrders: 2,
      totalSpend: "₹5,100",
      loyaltyTier: "Silver Member",
      preferredCategory: "Co-ord Sets"
    }
  ],

  // Size Guide Chart Data
  sizeGuide: [
    { size: "XS", bust: "32\"", waist: "26\"", hips: "36\"", length: "42\"" },
    { size: "S", bust: "34\"", waist: "28\"", hips: "38\"", length: "43\"" },
    { size: "M", bust: "36\"", waist: "30\"", hips: "40\"", length: "44\"" },
    { size: "L", bust: "38\"", waist: "32\"", hips: "42\"", length: "44\"" },
    { size: "XL", bust: "40\"", waist: "34\"", hips: "44\"", length: "45\"" },
    { size: "XXL", bust: "42\"", waist: "36\"", hips: "46\"", length: "45\"" }
  ]
};

// Export to window
window.AURA_DATA = AURA_DATA;
