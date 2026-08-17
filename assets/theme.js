(() => {
  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));

  const money = (n) =>
    new Intl.NumberFormat("en-IN", {
      style: "currency",
      currency: "INR",
      maximumFractionDigits: 0,
    }).format(n);

  /* Header */
  const header = $(".header[data-header]");
  if (header) {
    const onScroll = () => header.classList.toggle("is-scrolled", window.scrollY > 8);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  const path = location.pathname.replace(/index\.html$/, "").replace(/\/$/, "");
  $$(".nav a, .mobile-nav a").forEach((a) => {
    const href = a.getAttribute("href") || "";
    const linkPath = new URL(href, location.href).pathname.replace(/index\.html$/, "").replace(/\/$/, "");
    if (linkPath === path) a.classList.add("is-active");
  });

  const menuBtn = $("[data-menu-toggle]");
  const mobileNav = $("[data-mobile-nav]");
  if (menuBtn && mobileNav) {
    menuBtn.addEventListener("click", () => {
      const open = mobileNav.classList.toggle("is-open");
      menuBtn.setAttribute("aria-expanded", String(open));
    });
    $$("a", mobileNav).forEach((a) =>
      a.addEventListener("click", () => {
        mobileNav.classList.remove("is-open");
        menuBtn.setAttribute("aria-expanded", "false");
      })
    );
  }

  /* Pack selector */
  const offer = $("[data-offer]");
  if (offer) {
    const packs = $$("[data-pack]", offer);
    const priceEl = $("[data-price]", offer);
    const compareEl = $("[data-compare]", offer);
    const form = $("[data-product-form]", offer);

    const apply = (btn) => {
      packs.forEach((p) => {
        p.classList.toggle("is-active", p === btn);
        p.setAttribute("aria-pressed", String(p === btn));
      });
      const price = Number(btn.dataset.price || 0);
      const compare = Number(btn.dataset.compare || 0);
      if (priceEl) priceEl.textContent = money(price);
      if (compareEl) {
        compareEl.textContent = compare > price ? money(compare) : "";
        compareEl.hidden = !(compare > price);
      }
      if (form) {
        const idInput = $("[name='id']", form);
        if (idInput && btn.dataset.variantId) idInput.value = btn.dataset.variantId;
      }
    };

    packs.forEach((btn) =>
      btn.addEventListener("click", () => apply(btn))
    );
    const active = packs.find((p) => p.classList.contains("is-active")) || packs[0];
    if (active) apply(active);
  }

  /* Cart */
  const CART_KEY = "kj-cart";
  const readCart = () => {
    try {
      return JSON.parse(localStorage.getItem(CART_KEY) || "[]");
    } catch {
      return [];
    }
  };
  const writeCart = (items) => localStorage.setItem(CART_KEY, JSON.stringify(items));

  const countEls = $$("[data-cart-count]");
  const setCount = (n) => countEls.forEach((el) => (el.textContent = String(n)));

  const toast = $("[data-toast]");
  const showToast = (msg) => {
    if (!toast) return;
    toast.textContent = msg;
    toast.classList.add("is-on");
    setTimeout(() => toast.classList.remove("is-on"), 2200);
  };

  const drawer = $("[data-drawer]");
  const linesEls = $$("[data-cart-lines]");
  const subtotalEls = $$("[data-subtotal]");
  const emptyEls = $$("[data-cart-empty]");

  const renderCart = () => {
    const items = readCart();
    setCount(items.reduce((s, i) => s + i.qty, 0));
    const html = items.length
      ? items
          .map(
            (i, idx) => `
        <article class="cart-line">
          <img src="${i.image}" alt="" width="64" height="64">
          <div>
            <strong>${i.title}</strong>
            <small>${i.option}</small>
            <div>Qty ${i.qty}</div>
          </div>
          <div>
            <div>${money(i.price * i.qty)}</div>
            <button type="button" class="icon-btn" data-remove="${idx}" aria-label="Remove">×</button>
          </div>
        </article>`
          )
          .join("")
      : "";
    linesEls.forEach((el) => {
      el.innerHTML = html;
      $$("[data-remove]", el).forEach((btn) =>
        btn.addEventListener("click", () => {
          const next = readCart();
          next.splice(Number(btn.dataset.remove), 1);
          writeCart(next);
          renderCart();
        })
      );
    });
    emptyEls.forEach((el) => {
      el.hidden = items.length > 0;
    });
    const total = items.reduce((s, i) => s + i.price * i.qty, 0);
    subtotalEls.forEach((el) => {
      el.textContent = money(total);
    });
  };

  const openDrawer = () => {
    if (!drawer) return;
    drawer.classList.add("is-open");
    drawer.setAttribute("aria-hidden", "false");
  };
  const closeDrawer = () => {
    if (!drawer) return;
    drawer.classList.remove("is-open");
    drawer.setAttribute("aria-hidden", "true");
  };

  $$("[data-open-cart]").forEach((b) => b.addEventListener("click", openDrawer));
  $$("[data-close-cart]").forEach((b) => b.addEventListener("click", closeDrawer));

  const addToShopifyCart = async (form) => {
    const data = new FormData(form);
    const variantId = data.get("id");
    if (!variantId || String(variantId).startsWith("demo-")) return false;
    try {
      const res = await fetch("/cart/add.js", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          items: [{ id: Number(variantId), quantity: Number(data.get("quantity") || 1) }],
        }),
      });
      return res.ok;
    } catch {
      return false;
    }
  };

  $$("[data-product-form]").forEach((form) => {
    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      const shopifyOk = await addToShopifyCart(form);
      const activePack = $("[data-pack].is-active") || $("[data-pack]");
      const item = {
        title: form.dataset.title || "Humic + Fulvic Soil Conditioner",
        option: activePack ? activePack.dataset.label : "30 capsules",
        price: Number(activePack?.dataset.price || form.dataset.price || 499),
        qty: Number(new FormData(form).get("quantity") || 1),
        image: form.dataset.image || "",
      };
      if (!shopifyOk) {
        const items = readCart();
        const found = items.find((i) => i.option === item.option);
        if (found) found.qty += item.qty;
        else items.push(item);
        writeCart(items);
      }
      renderCart();
      showToast("Added to cart");
      openDrawer();
    });
  });

  renderCart();

  /* 3D product */
  const stage = $("[data-stage]");
  if (stage) {
    const bottle = $("[data-bottle]", stage);
    let rot = -8;
    let dragging = false;
    let lastX = 0;

    const setRot = (v) => {
      rot = Math.max(-28, Math.min(28, v));
      if (bottle) bottle.style.transform = `rotateY(${rot}deg) rotateX(${Math.abs(rot) * 0.08}deg)`;
    };
    setRot(rot);

    const start = (x) => {
      dragging = true;
      lastX = x;
    };
    const move = (x) => {
      if (!dragging) return;
      setRot(rot + (x - lastX) * 0.35);
      lastX = x;
    };
    const end = () => {
      dragging = false;
    };

    stage.addEventListener("pointerdown", (e) => {
      start(e.clientX);
      stage.setPointerCapture(e.pointerId);
    });
    stage.addEventListener("pointermove", (e) => move(e.clientX));
    stage.addEventListener("pointerup", end);
    stage.addEventListener("pointercancel", end);
    stage.addEventListener(
      "wheel",
      (e) => {
        if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) {
          e.preventDefault();
          setRot(rot + e.deltaX * 0.08);
        }
      },
      { passive: false }
    );

    $$("[data-hotspot]", stage).forEach((btn) => {
      btn.addEventListener("click", (e) => {
        e.stopPropagation();
        $$("[data-hotspot]", stage).forEach((h) => h.classList.toggle("is-open", h === btn && !btn.classList.contains("is-open")));
      });
    });
  }

  /* Newsletter */
  $$("[data-newsletter]").forEach((form) => {
    form.addEventListener("submit", (e) => {
      const email = $("input[type='email']", form);
      if (email && !email.value.includes("@")) {
        e.preventDefault();
        showToast("Please enter a valid email.");
        return;
      }
      if (!form.action || form.action.includes("#")) {
        e.preventDefault();
        showToast("Thank you for subscribing.");
        form.reset();
      }
    });
  });

  /* Year */
  $$("[data-year]").forEach((el) => {
    el.textContent = String(new Date().getFullYear());
  });
})();
