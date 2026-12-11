"""
AURA BOUTIQUE - AI Content Generator Service
Generates targeted marketing copy for Indian boutique fashion across:
- Instagram (Reels & Feed)
- Facebook Ads
- WhatsApp VIP Concierge
- Google Ads (Headline & Description)
Includes deterministic local generation engine and optional external LLM API integration.
"""

import os
import json
import urllib.request
import urllib.error

# Check for configured external API keys
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "").strip() or os.environ.get("AI_API_KEY", "").strip()


def generate_marketing_content(params):
    """
    Generates multi-channel copy using either local rule-based synthesis
    or external LLM if credentials are provided in .env.
    """
    product_name = params.get("product_name", "AURA Boutique Ensemble")
    description = params.get("description", "")
    audience = params.get("audience", "Young Professionals & Gen Z")
    platform = params.get("platform", "Instagram")
    tone = params.get("tone", "Luxury & Poetic")
    objective = params.get("objective", "Conversions & Sales")
    segment = params.get("segment", "All Shoppers")
    offer = params.get("offer", "15% OFF with code AURA15")
    category = params.get("category", "fashion")

    engine_used = "Deterministic SME Boutique Engine (Local)"

    # If external API key is present, attempt LLM call
    if OPENAI_API_KEY:
        try:
            llm_result = call_external_llm(params)
            if llm_result:
                llm_result["engine_used"] = "OpenAI GPT-4o-mini (External API)"
                return llm_result
        except Exception as e:
            engine_used = f"Deterministic Local Engine (External API Error: {str(e)[:40]})"

    # Deterministic Local High-Quality Generation Engine
    content = synthesize_local_content(
        product_name=product_name,
        description=description,
        audience=audience,
        platform=platform,
        tone=tone,
        objective=objective,
        segment=segment,
        offer=offer,
        category=category
    )
    content["engine_used"] = engine_used
    return content


def synthesize_local_content(product_name, description, audience, platform, tone, objective, segment, offer, category):
    """Local synthesis with tailored boutique vocabulary."""
    
    # Tone adjectives
    tone_prefixes = {
        "Luxury & Poetic": "Step into ethereal grace. Where timeless Indian handcrafting meets modern poise.",
        "Chic & Trendy": "Effortless glam alert! Elevate your daily rotation with modern flair.",
        "Festive & Warm": "Celebrate your cherished moments in authentic heritage drapes woven for royalty.",
        "Direct & Promotional": "Limited Atelier Drop! Upgrade your wardrobe before seasonal stock runs out."
    }
    tone_intro = tone_prefixes.get(tone, tone_prefixes["Luxury & Poetic"])

    hashtags = [
        "#AuraBoutique",
        "#BoutiqueFashion",
        f"#{product_name.replace(' ', '')}",
        "#HandcraftedLuxury",
        "#IndianFashion",
        "#FestiveWear",
        "#ChicWardrobe",
        "#SustainableFashion",
        "#BengaluruStyle"
    ]

    # Instagram
    ig_caption = f"""{tone_intro} ✨

Introducing the {product_name} — designed thoughtfully for {audience.lower()} who appreciate intricate craftsmanship and breathable comfort.

💎 Features: {description if description else 'Artisanal handcrafting with subtle boutique detailing'}
🌸 Tailored for: {segment} & {audience}
🏷️ Privilege: {offer} + Complimentary Pan-India Shipping over ₹999.

Elevate your presence. Every drape tells your story."""

    ig_cta = "Tap the link in bio to shop the limited drop. Use coupon: AURA15"

    # Facebook Ad
    fb_copy = f"""Looking for exquisite {category} tailored to perfection? 

Discover the {product_name} at AURA BOUTIQUE. Handcrafted in limited atelier batches for {audience.lower()}. Enjoy {offer} today with seamless door delivery."""

    # WhatsApp VIP
    wa_msg = f"""✨ *AURA BOUTIQUE — Private Atelier Preview* ✨

Dear Valued Patron,

We are pleased to present the *{product_name}*, curated specifically for our {segment.lower()}.

💎 *Product Highlight*: {description[:90] if description else 'Pure boutique handcrafting'}
🎀 *Styled For*: {audience}
🏷️ *Exclusive Welcome*: Enjoy *{offer}*.

Reply *"RESERVE"* to hold your bespoke size or chat with our personal stylist!"""

    # Google Ads
    google_headline = f"{product_name} | AURA Boutique Official"
    google_description = f"Handcrafted boutique {category} designed for {audience}. Enjoy {offer} + Fast Pan-India Delivery. Shop today!"

    return {
        "platform": platform,
        "caption": ig_caption if platform == "Instagram" else (wa_msg if platform == "WhatsApp" else fb_copy),
        "adCopy": fb_copy,
        "whatsAppMessage": wa_msg,
        "googleHeadline": google_headline,
        "googleDescription": google_description,
        "hashtags": " ".join(hashtags),
        "cta": ig_cta,
        "targetSegment": segment,
        "tone": tone
    }


def call_external_llm(params):
    """Optional external OpenAI request (invoked only if OPENAI_API_KEY is configured)."""
    url = "https://api.openai.com/v1/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {OPENAI_API_KEY}"
    }

    prompt = f"""
    You are the head copywriter for AURA BOUTIQUE, a luxury Indian fashion boutique.
    Write advertising copy for the product: {params.get('product_name')}
    Category: {params.get('category')}
    Audience: {params.get('audience')}
    Platform: {params.get('platform')}
    Tone: {params.get('tone')}
    Offer: {params.get('offer')}

    Return JSON with:
    caption, adCopy, whatsAppMessage, googleHeadline, googleDescription, hashtags, cta
    """

    data = {
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": prompt}],
        "response_format": {"type": "json_object"}
    }

    req = urllib.request.Request(url, data=json.dumps(data).encode("utf-8"), headers=headers)
    with urllib.request.urlopen(req, timeout=10) as response:
        result = json.loads(response.read().decode("utf-8"))
        content = json.loads(result["choices"][0]["message"]["content"])
        return content
