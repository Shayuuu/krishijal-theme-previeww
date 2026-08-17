# -*- coding: utf-8 -*-
from pathlib import Path

ROOT = Path(__file__).parent

HEAD = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="theme-color" content="#0f3d2e">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Manrope:wght@400;600;700;800&family=Noto+Sans+Devanagari:wght@500;700&display=swap">
  <link rel="stylesheet" href="/assets/theme.css">
  <script src="/assets/theme.js" defer></script>
</head>
<body>
  <a class="skip-link" href="#MainContent">Skip to content</a>
  <div class="announce" role="region" aria-label="Announcement">
    <div class="announce__track">
      <div class="announce__item">Free shipping on orders above ₹999</div>
      <div class="announce__item">70% Potassium Humate + 25% Fulvic Acid</div>
      <div class="announce__item hindi">स्वस्थ मिट्टी, बेहतर फसल, खुशहाल किसान</div>
      <div class="announce__item">Free shipping on orders above ₹999</div>
      <div class="announce__item">70% Potassium Humate + 25% Fulvic Acid</div>
      <div class="announce__item hindi">स्वस्थ मिट्टी, बेहतर फसल, खुशहाल किसान</div>
    </div>
  </div>
  <header class="header" data-header>
    <div class="container header__inner">
      <a class="logo" href="/" aria-label="KrishiJal">
        <svg class="logo__mark" viewBox="0 0 56 56" aria-hidden="true">
          <path d="M28 8c9 0 16 9 16 18 0 10-7 17-16 20-9-3-16-10-16-20 0-9 7-18 16-18z" fill="none" stroke="#D4AF37" stroke-width="2"/>
          <path d="M28 32c-4-6-3.5-12 0-15 3.5 3 4 9 0 15z" fill="#D4AF37"/>
          <path d="M24 24c-5-2-6-8-3-11" fill="none" stroke="#76B82D" stroke-width="1.8" stroke-linecap="round"/>
          <path d="M32 24c5-2 6-8 3-11" fill="none" stroke="#76B82D" stroke-width="1.8" stroke-linecap="round"/>
        </svg>
        <span class="logo__text">Krishi<span>Jal</span></span>
      </a>
      <nav class="nav" aria-label="Primary">
        <a href="/">Home</a>
        <a href="/shop/">Shop</a>
        <a href="/benefits/">Benefits</a>
        <a href="/how-to-use/">How to use</a>
        <a href="/science/">Science</a>
        <a href="/about/">Our story</a>
        <a href="/faq/">FAQ</a>
      </nav>
      <div class="header__actions">
        <button class="icon-btn cart-wrap" type="button" data-open-cart aria-label="Cart">
          <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M4 6h2l2.2 10h9.6L20 8H7"/><circle cx="10" cy="20" r="1.4"/><circle cx="17" cy="20" r="1.4"/></svg>
          <span class="cart-count" data-cart-count>0</span>
        </button>
        <button class="icon-btn menu-toggle" type="button" data-menu-toggle aria-expanded="false" aria-label="Menu">
          <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
        </button>
      </div>
    </div>
    <nav class="mobile-nav" data-mobile-nav aria-label="Mobile">
      <a href="/">Home</a>
      <a href="/shop/">Shop</a>
      <a href="/benefits/">Benefits</a>
      <a href="/how-to-use/">How to use</a>
      <a href="/science/">Science</a>
      <a href="/about/">Our story</a>
      <a href="/faq/">FAQ</a>
      <a href="/cart/">Cart</a>
    </nav>
  </header>
  <main id="MainContent">
"""

FOOT = """
  </main>
  <footer class="footer">
    <div class="container">
      <div class="footer__grid">
        <div class="footer__brand">
          <a class="logo" href="/"><span class="logo__text">Krishi<span>Jal</span></span></a>
          <p>Science-backed soil conditioners for farmers who want better yields without harming the land.</p>
          <p class="hindi" style="color:#d4af37">स्वस्थ मिट्टी, बेहतर फसल, खुशहाल किसान</p>
        </div>
        <div>
          <h3>Explore</h3>
          <ul>
            <li><a href="/shop/">Shop</a></li>
            <li><a href="/how-to-use/">How to use</a></li>
            <li><a href="/science/">Science</a></li>
            <li><a href="/about/">Our story</a></li>
            <li><a href="/faq/">FAQ</a></li>
          </ul>
        </div>
        <div>
          <h3>Talk to us</h3>
          <ul>
            <li><a href="mailto:hello@krishijal.in">hello@krishijal.in</a></li>
            <li><a href="tel:+919000000000">+91 90000 00000</a></li>
          </ul>
        </div>
        <div>
          <h3>Season notes</h3>
          <p>Crop calendars, soil tips, and offer alerts.</p>
          <form class="newsletter" data-newsletter action="#">
            <label class="visually-hidden" for="FooterEmail">Email</label>
            <input id="FooterEmail" type="email" name="email" placeholder="Your email" required>
            <button class="btn btn--gold" type="submit">Join</button>
          </form>
        </div>
      </div>
      <div class="footer__bottom">
        <span>© <span data-year></span> KrishiJal. All rights reserved.</span>
        <div class="certs">
          <span>Made in India</span>
          <span>ISO 9001:2015</span>
          <span>Please recycle</span>
        </div>
      </div>
    </div>
  </footer>
  <div class="drawer" data-drawer aria-hidden="true">
    <div class="drawer__overlay" data-close-cart></div>
    <aside class="drawer__panel" role="dialog" aria-label="Your cart">
      <div class="drawer__head">
        <h2>Your cart</h2>
        <button class="icon-btn" type="button" data-close-cart aria-label="Close">×</button>
      </div>
      <p data-cart-empty>Your cart is empty.</p>
      <div data-cart-lines></div>
      <div class="drawer__foot">
        <p><span>Subtotal</span> <strong data-subtotal>₹0</strong></p>
        <a class="btn btn--gold btn--full" href="/cart/">Checkout</a>
      </div>
    </aside>
  </div>
  <div class="toast" data-toast role="status"></div>
</body>
</html>
"""

PAGES = {}

PAGES["index.html"] = (
    "KrishiJal — Healthy Soil. Stronger Crops. Better Harvests.",
    "Water-soluble Humic + Fulvic soil conditioner with 70% Potassium Humate and 25% Fulvic Acid.",
    r"""
    <section class="hero">
      <div class="hero__media" aria-hidden="true">
        <img src="/assets/hero-field.jpg" alt="" width="1600" height="900" fetchpriority="high">
      </div>
      <div class="container hero__grid">
        <div class="reveal">
          <p class="hero__kicker">Humic + Fulvic Soil Conditioner</p>
          <h1>Healthy Soil. Stronger Crops. Better Harvests.</h1>
          <p class="hero__hindi hindi">स्वस्थ मिट्टी, बेहतर फसल, खुशहाल किसान</p>
          <p>Water-soluble capsule technology enriched with 70% Potassium Humate and 25% Fulvic Acid — built for farmers who want better yields without harming the land.</p>
          <div class="hero__actions">
            <a class="btn btn--gold" href="/shop/">Shop soil conditioner</a>
            <a class="btn btn--ghost" href="/how-to-use/">See how it works</a>
          </div>
          <div class="hero__stats">
            <div class="hero__stat"><strong>70%</strong><span>Potassium Humate</span></div>
            <div class="hero__stat"><strong>25%</strong><span>Fulvic Acid</span></div>
            <div class="hero__stat"><strong>30</strong><span>Water-soluble capsules</span></div>
          </div>
        </div>
        <div class="hero__product reveal">
          <img src="/assets/product-bottle.jpg" alt="KrishiJal Humic + Fulvic Soil Conditioner" width="420" height="560">
          <div class="hero__badge">30 capsules</div>
        </div>
      </div>
    </section>
    <div class="formula-bar">Enriched with 70% Potassium Humate &nbsp;|&nbsp; 25% Fulvic Acid &nbsp;|&nbsp; For all crops</div>
    <section class="section">
      <div class="container">
        <div class="trust">
          <article class="trust__item"><div class="trust__icon"><svg viewBox="0 0 48 48" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M18 6h12M22 6v10L10 40h28L26 16V6"/></svg></div><div><strong>Science-backed</strong><span>70% Potassium Humate</span></div></article>
          <article class="trust__item"><div class="trust__icon"><svg viewBox="0 0 48 48" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M10 38c18-4 26-18 28-30-14 2-26 12-28 30z"/></svg></div><div><strong>100% eco-friendly</strong><span>Safe for soil &amp; crops</span></div></article>
          <article class="trust__item"><div class="trust__icon"><svg viewBox="0 0 48 48" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="24" cy="24" r="16"/></svg></div><div><strong>Made in India</strong><span>Built for Indian farms</span></div></article>
          <article class="trust__item"><div class="trust__icon"><svg viewBox="0 0 48 48" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M24 6l16 8v12c0 10-7 16-16 18C15 42 8 36 8 26V14z"/></svg></div><div><strong>ISO 9001:2015</strong><span>Quality you can trust</span></div></article>
        </div>
      </div>
    </section>
    <section class="section section--cream">
      <div class="container">
        <div class="section__head">
          <div>
            <p class="eyebrow">Flagship formula</p>
            <h2 class="section__title">One capsule. Stronger soil.</h2>
            <p class="section__lead">Choose a pack on the shop page — 30, 60, or 90 water-soluble capsules.</p>
          </div>
          <a class="btn btn--forest" href="/shop/">Go to shop</a>
        </div>
        <div class="benefits">
          <article class="benefit"><h3>Stronger roots</h3><p>Deeper root mass from the first sprays.</p></article>
          <article class="benefit"><h3>Better water holding</h3><p>Moisture stays in the root zone longer.</p></article>
          <article class="benefit"><h3>Higher yield</h3><p>Nutrient uptake that shows up at harvest.</p></article>
          <article class="benefit"><h3>Healthier soil</h3><p>Fertility that works this season and the next.</p></article>
        </div>
      </div>
    </section>
    <section class="section">
      <div class="container">
        <div class="cta">
          <div class="cta__body">
            <p class="eyebrow" style="color:#f3d77a">Start this season right</p>
            <h2 class="section__title">Feed the soil. The harvest will follow.</h2>
            <p class="section__lead">Shop a capsule pack and put healthier roots to work in the next 15 days.</p>
            <div class="hero__actions"><a class="btn btn--gold" href="/shop/">Shop KrishiJal</a></div>
          </div>
          <div class="cta__media"><img src="/assets/roots-soil.jpg" alt="Healthy plant roots in soil" width="640" height="420"></div>
        </div>
      </div>
    </section>
    """,
)

PAGES["shop/index.html"] = (
    "Shop — KrishiJal Soil Conditioner",
    "Buy KrishiJal Humic + Fulvic water-soluble capsules. 30, 60, and 90 capsule packs.",
    r"""
    <section class="page-banner"><div class="container"><p class="eyebrow" style="color:#f3d77a">Shop</p><h1>Humic + Fulvic Soil Conditioner</h1><p>Water-soluble capsules. Pick a pack. Spray every 15–20 days.</p></div></section>
    <section class="section section--cream">
      <div class="container">
        <div class="offer" data-offer>
          <div class="offer__visual">
            <img src="/assets/product-bottle.jpg" alt="Humic + Fulvic Soil Conditioner" width="340" height="460">
            <div class="offer__chip">For all crops · 100% eco-friendly</div>
          </div>
          <div>
            <p class="eyebrow">Flagship formula</p>
            <h2 class="section__title">Humic + Fulvic Soil Conditioner</h2>
            <p class="section__lead">Easy-to-use water-soluble capsules that improve soil fertility, water retention, root strength, and nutrient absorption.</p>
            <p><span class="price-now" data-price>₹499</span> <small data-compare></small></p>
            <div class="packs" role="list">
              <button class="pack is-active" type="button" data-pack data-price="499" data-compare="599" data-label="Starter pack" aria-pressed="true"><span class="pack__radio"></span><span><strong>Starter pack</strong><small>30 capsules · 1 acre start</small></span><span class="pack__price">₹499<s>₹599</s></span></button>
              <button class="pack" type="button" data-pack data-price="899" data-compare="1198" data-label="Visible results pack" aria-pressed="false"><span class="pack__radio"></span><span><strong>Visible results pack <span class="pack__tag">Most popular</span></strong><small>60 capsules</small></span><span class="pack__price">₹899<s>₹1,198</s></span></button>
              <button class="pack" type="button" data-pack data-price="1199" data-compare="1797" data-label="Season value pack" aria-pressed="false"><span class="pack__radio"></span><span><strong>Season value pack <span class="pack__tag">Best value</span></strong><small>90 capsules</small></span><span class="pack__price">₹1,199<s>₹1,797</s></span></button>
            </div>
            <ul class="highlights">
              <li>1 capsule → 15 L sprayer coverage</li>
              <li>Repeat every 15–20 days</li>
              <li>Best applied in morning or evening</li>
            </ul>
            <form data-product-form data-title="Humic + Fulvic Soil Conditioner" data-image="/assets/product-bottle.jpg" data-price="499">
              <input type="hidden" name="id" value="demo-1">
              <input type="hidden" name="quantity" value="1">
              <button class="btn btn--gold btn--full" type="submit">Add to cart</button>
            </form>
          </div>
        </div>
      </div>
    </section>
    """,
)

PAGES["benefits/index.html"] = (
    "Benefits — KrishiJal",
    "Stronger roots, better water retention, higher yield, and healthier soil.",
    r"""
    <section class="page-banner"><div class="container"><p class="eyebrow" style="color:#f3d77a">From the roots up</p><h1>What healthy soil actually does</h1><p>Four field-proven outcomes from a single, easy capsule routine.</p></div></section>
    <section class="section">
      <div class="container">
        <div class="benefits">
          <article class="benefit"><div class="benefit__icon"><svg viewBox="0 0 48 48" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M24 6v14M24 20c-6 8-10 14-14 22M24 20c6 8 10 14 14 22"/></svg></div><h3>Stronger roots</h3><p>Stimulates root mass so crops stand stronger and absorb more from every irrigation.</p></article>
          <article class="benefit"><div class="benefit__icon"><svg viewBox="0 0 48 48" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M24 6c10 12 16 20 16 28a16 16 0 0 1-32 0c0-8 6-16 16-28z"/></svg></div><h3>Better water retention</h3><p>Improves soil structure so moisture stays in the root zone longer — especially in dry spells.</p></article>
          <article class="benefit"><div class="benefit__icon"><svg viewBox="0 0 48 48" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M10 38c8-2 14-10 16-20 6 2 12 8 14 16-8 0-16 2-30 4z"/></svg></div><h3>Higher yield</h3><p>Better nutrient uptake and plant vigour that shows up at harvest, not just on the label.</p></article>
          <article class="benefit"><div class="benefit__icon"><svg viewBox="0 0 48 48" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M8 34c6-4 10-4 16 0s10 4 16 0M24 34V16"/></svg></div><h3>Improves soil health</h3><p>Rebuilds fertility and helps the land work harder this season and the next.</p></article>
        </div>
        <div class="hero__actions" style="margin-top:2rem"><a class="btn btn--gold" href="/shop/">Shop the formula</a></div>
      </div>
    </section>
    """,
)

PAGES["how-to-use/index.html"] = (
    "How to use — KrishiJal",
    "Dissolve, activate, and apply. One capsule into a 15 L sprayer tank.",
    r"""
    <section class="page-banner"><div class="container"><p class="eyebrow" style="color:#f3d77a">Easy 3-step process</p><h1>Dissolve. Activate. Apply.</h1><p>Water-soluble capsule technology — consistent results without complicated mixing.</p></div></section>
    <section class="section">
      <div class="container">
        <div class="steps">
          <article class="step"><div class="step__num">01</div><div><h3>Dissolve</h3><p>Open 1 capsule and add it to 1 glass (200–250 ml) of clean water.</p><div class="step__meta">Step 1</div></div></article>
          <article class="step"><div class="step__num">02</div><div><h3>Activate</h3><p>Stir well and let it stand for 1–2 hours for best results.</p><div class="step__meta">Step 2</div></div></article>
          <article class="step"><div class="step__num">03</div><div><h3>Apply</h3><p>Pour the prepared solution into a 15 L sprayer tank, fill with water, and spray evenly on crops.</p><div class="step__meta">Step 3</div></div></article>
        </div>
        <div class="usage-row">
          <span>Suitable for all crops</span>
          <span>Repeat every 15–20 days</span>
          <span>Best applied in morning or evening</span>
        </div>
        <div class="hero__actions" style="margin-top:2rem"><a class="btn btn--gold" href="/shop/">Buy capsules</a></div>
      </div>
    </section>
    """,
)

PAGES["science/index.html"] = (
    "Science — KrishiJal",
    "70% Potassium Humate and 25% Fulvic Acid. Explore the formula.",
    r"""
    <section class="page-banner"><div class="container"><p class="eyebrow" style="color:#f3d77a">Inside the capsule</p><h1>Explore the formula</h1><p>Drag the bottle. Open a hotspot. See why farmers switch to water-soluble capsules.</p></div></section>
    <section class="section section--deep">
      <div class="container">
        <div class="stage">
          <div class="stage__canvas" data-stage>
            <div class="stage__bottle" data-bottle>
              <img src="/assets/product-bottle.jpg" alt="KrishiJal bottle" width="420" height="520" draggable="false">
            </div>
            <button class="hotspot" type="button" data-hotspot style="top:26%;left:30%" aria-label="70% Potassium Humate"><span class="hotspot__card"><strong>70% Potassium Humate</strong><div>Feeds soil biology and improves fertility from the root zone up.</div></span></button>
            <button class="hotspot" type="button" data-hotspot style="top:48%;left:62%" aria-label="25% Fulvic Acid"><span class="hotspot__card"><strong>25% Fulvic Acid</strong><div>Carries nutrients into the plant for faster, cleaner uptake.</div></span></button>
            <button class="hotspot" type="button" data-hotspot style="top:72%;left:38%" aria-label="30 capsules"><span class="hotspot__card"><strong>30 capsules</strong><div>One capsule. One 15 L tank.</div></span></button>
            <p class="stage__hint">Drag to rotate · tap gold dots</p>
          </div>
          <div class="science-list">
            <article><h3>Humic — the soil builder</h3><p>Potassium humate improves soil structure, water holding, and the soil’s ability to keep nutrients where roots can use them.</p></article>
            <article><h3>Fulvic — the nutrient carrier</h3><p>Fulvic acid chelates minerals and helps them move into the plant more efficiently.</p></article>
            <article><h3>Capsule convenience</h3><p>No drums, no spoons, no guesswork. Open, dissolve, wait, spray.</p></article>
          </div>
        </div>
      </div>
    </section>
    """,
)

PAGES["about/index.html"] = (
    "Our story — KrishiJal",
    "KrishiJal is an agricultural solutions brand dedicated to soil health and better harvests.",
    r"""
    <section class="page-banner"><div class="container"><p class="eyebrow" style="color:#f3d77a">Our story</p><h1>Healthy soil is the harvest.</h1><p class="hindi">स्वस्थ मिट्टी, बेहतर फसल, खुशहाल किसान</p></div></section>
    <section class="section section--cream">
      <div class="container">
        <div class="about">
          <div class="about__media"><img src="/assets/farmer-soil.jpg" alt="Farmer holding healthy soil" width="720" height="576"></div>
          <div>
            <p>KrishiJal is an innovative agricultural solutions brand dedicated to improving soil health and enhancing crop productivity through science-backed, eco-friendly products. Designed for farmers who seek better yields with sustainable farming practices, KrishiJal offers advanced soil conditioning solutions that strengthen plant growth from the roots up.</p>
            <p>Our flagship Humic + Fulvic Soil Conditioner is enriched with 70% Potassium Humate and 25% Fulvic Acid. Every product is developed with a focus on efficiency, quality, and environmental responsibility — helping farmers achieve higher yields while nurturing the land for future generations.</p>
            <blockquote class="quote hindi">स्वस्थ मिट्टी, बेहतर फसल, खुशहाल किसान</blockquote>
          </div>
        </div>
      </div>
    </section>
    <section class="section section--forest">
      <div class="container">
        <div class="section__head"><div><p class="eyebrow" style="color:#f3d77a">For all crops</p><h2 class="section__title">One routine. Every field.</h2></div></div>
        <img src="/assets/crops-variety.jpg" alt="Crop varieties" width="1200" height="280" style="margin-bottom:1.5rem;border-radius:1.5rem;width:100%;height:280px;object-fit:cover">
        <div class="crops">
          <article class="crop"><strong>Paddy</strong><span>Tillering &amp; grain fill</span></article>
          <article class="crop"><strong>Wheat</strong><span>Rooting &amp; ear formation</span></article>
          <article class="crop"><strong>Cotton</strong><span>Boll setting support</span></article>
          <article class="crop"><strong>Sugarcane</strong><span>Cane vigour</span></article>
          <article class="crop"><strong>Vegetables</strong><span>Nursery to harvest</span></article>
          <article class="crop"><strong>Orchards</strong><span>Flowering &amp; fruit set</span></article>
        </div>
      </div>
    </section>
    """,
)

PAGES["faq/index.html"] = (
    "FAQ — KrishiJal",
    "Answers on crops, spray timing, mixing, and capsule contents.",
    r"""
    <section class="page-banner"><div class="container"><p class="eyebrow" style="color:#f3d77a">Questions</p><h1>Before you add it to the tank</h1></div></section>
    <section class="section section--cream">
      <div class="container">
        <div class="faq">
          <details open><summary>Which crops can I use KrishiJal on?</summary><p>It is formulated for all crops — cereals, pulses, vegetables, sugarcane, cotton, and orchards. Follow the same 1 capsule to 15 L sprayer method.</p></details>
          <details><summary>How often should I spray?</summary><p>Repeat every 15–20 days. Apply in the morning or evening for best absorption.</p></details>
          <details><summary>Why wait 1–2 hours after mixing?</summary><p>The activate step lets the humic and fulvic fractions fully dissolve so the spray is even and effective.</p></details>
          <details><summary>Is it safe and eco-friendly?</summary><p>Yes. KrishiJal is 100% safe and eco-friendly when used as directed.</p></details>
          <details><summary>What is in each capsule?</summary><p>70% Potassium Humate and 25% Fulvic Acid in a water-soluble capsule.</p></details>
        </div>
      </div>
    </section>
    """,
)

PAGES["cart/index.html"] = (
    "Cart — KrishiJal",
    "Review your KrishiJal capsule pack before checkout.",
    r"""
    <section class="page-banner"><div class="container"><p class="eyebrow" style="color:#f3d77a">Cart</p><h1>Your order</h1><p>Capsule packs stay in your cart across pages.</p></div></section>
    <section class="section">
      <div class="container" style="max-width:720px">
        <p data-cart-empty>Your cart is empty. <a href="/shop/">Continue shopping</a>.</p>
        <div data-cart-lines></div>
        <div class="drawer__foot" style="margin-top:1.5rem">
          <p>Subtotal <strong data-subtotal>₹0</strong></p>
          <a class="btn btn--gold" href="/shop/">Continue shopping</a>
        </div>
      </div>
    </section>
    """,
)


def write_page(rel, title, desc, body):
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    html = HEAD.format(title=title, description=desc) + body + FOOT
    path.write_text(html, encoding="utf-8")
    print("wrote", rel)


for rel, (title, desc, body) in PAGES.items():
    write_page(rel, title, desc, body)

# Keep old preview.html working: redirect to home
(ROOT / "preview.html").write_text(
    '<!doctype html><meta http-equiv="refresh" content="0; url=/"><script>location.replace("/")</script>',
    encoding="utf-8",
)
print("preview.html redirects to /")
