// ---------- 场次卡片：展开 / 收起（每个日期面板内独立） ----------
document.querySelectorAll(".batch-list").forEach((list) => {
  const cards = list.querySelectorAll(".batch-card");
  cards.forEach((card) => {
    card.addEventListener("click", () => {
      const shouldOpen = !card.classList.contains("is-open");
      cards.forEach((item) => {
        item.classList.remove("is-open");
        item.setAttribute("aria-expanded", "false");
      });
      if (shouldOpen) {
        card.classList.add("is-open");
        card.setAttribute("aria-expanded", "true");
      }
    });
  });
});

// ---------- 日期切换 ----------
const dayTabs = [...document.querySelectorAll(".day-tab")];
function selectDay(tab) {
  dayTabs.forEach((t) => {
    const active = t === tab;
    t.classList.toggle("is-active", active);
    t.setAttribute("aria-selected", String(active));
    t.tabIndex = active ? 0 : -1;
    document.getElementById(t.getAttribute("aria-controls")).hidden = !active;
  });
}
dayTabs.forEach((tab, i) => {
  tab.addEventListener("click", () => selectDay(tab));
  tab.addEventListener("keydown", (e) => {
    if (e.key !== "ArrowRight" && e.key !== "ArrowLeft") return;
    const next = dayTabs[(i + (e.key === "ArrowRight" ? 1 : -1) + dayTabs.length) % dayTabs.length];
    selectDay(next);
    next.focus();
  });
});

// ---------- 倒计时 ----------
const countdown = document.querySelector("[data-countdown]");
if (countdown) {
  const target = new Date(countdown.dataset.countdown).getTime();
  const units = {
    days: countdown.querySelector('[data-unit="days"]'),
    hours: countdown.querySelector('[data-unit="hours"]'),
    minutes: countdown.querySelector('[data-unit="minutes"]'),
  };
  const tick = () => {
    const diff = target - Date.now();
    if (Number.isNaN(target)) return;
    if (diff <= 0) {
      countdown.querySelector(".countdown-label").textContent = countdown.dataset.startedLabel || "";
      countdown.querySelector(".countdown-value").textContent = countdown.dataset.startedText || "♡";
      return;
    }
    units.days.textContent = Math.floor(diff / 86400000);
    units.hours.textContent = String(Math.floor((diff / 3600000) % 24)).padStart(2, "0");
    units.minutes.textContent = String(Math.floor((diff / 60000) % 60)).padStart(2, "0");
    setTimeout(tick, 30000);
  };
  tick();
}

// ---------- 宣传图 / 制品图 放大预览 ----------
const lightbox = document.querySelector(".lightbox");
const lightboxImg = lightbox ? lightbox.querySelector("img") : null;
function closeLightbox() {
  lightbox.hidden = true;
  lightboxImg.removeAttribute("src");
}
document.addEventListener("click", (e) => {
  if (!lightbox) return;
  const img = e.target.closest("img.gallery-img, img.goods-img");
  if (img) {
    lightboxImg.src = img.currentSrc || img.src;
    lightboxImg.alt = img.alt;
    lightbox.hidden = false;
    return;
  }
  if (!lightbox.hidden && (e.target === lightbox || e.target.closest(".lightbox-close"))) closeLightbox();
});
document.addEventListener("keydown", (e) => {
  if (lightbox && e.key === "Escape" && !lightbox.hidden) closeLightbox();
});

// ---------- 图片保护：禁止右键另存、拖拽、长按保存 ----------
const PROTECTED = "img.gallery-img, img.goods-img, .lightbox img, .art, .art img";
["contextmenu", "dragstart"].forEach((type) =>
  document.addEventListener(type, (e) => {
    if (e.target.closest && e.target.closest(PROTECTED)) e.preventDefault();
  })
);
document.querySelectorAll(PROTECTED).forEach((img) => img.setAttribute("draggable", "false"));

// ---------- 滚动进场动画 ----------
const revealObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("is-visible");
        revealObserver.unobserve(entry.target);
      }
    });
  },
  { threshold: 0.12 },
);

document.querySelectorAll(".reveal").forEach((section) => revealObserver.observe(section));

// ---------- 插画互动：点击弹跳 + 飘爱心；首页插画跟随鼠标轻微视差 ----------
const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
function burstHearts(x, y, marks = ["♥", "♡", "♥", "✧"]) {
  if (reduceMotion) return;
  for (let i = 0; i < 6; i++) {
    const h = document.createElement("span");
    h.className = "float-heart";
    h.textContent = marks[i % marks.length];
    h.style.left = x + "px";
    h.style.top = y + "px";
    h.style.setProperty("--dx", (Math.random() * 120 - 60).toFixed(0) + "px");
    h.style.setProperty("--rot", (Math.random() * 60 - 30).toFixed(0) + "deg");
    if (i % 3 === 0) h.style.color = "var(--thread)";
    if (i % 3 === 1 || h.textContent === "✿") h.style.color = "var(--blue-deep)";
    document.body.appendChild(h);
    setTimeout(() => h.remove(), 1200);
  }
}
document.querySelectorAll(".art").forEach((art) => {
  art.addEventListener("click", (e) => {
    const r = art.getBoundingClientRect();
    const x = e.clientX || r.left + r.width / 2;
    const y = e.clientY || r.top + r.height / 2;
    const pair = art.closest(".pair-art");
    if (pair) {
      // 结尾插画：两人靠近，中间飘爱心和蓝色小花，一会儿后分开
      const pr = pair.getBoundingClientRect();
      pair.classList.add("is-close");
      burstHearts(pr.left + pr.width / 2, pr.top + pr.height * 0.45, ["♥", "✿", "♡", "✿"]);
      clearTimeout(pair._t);
      pair._t = setTimeout(() => pair.classList.remove("is-close"), 1800);
      const ph = document.querySelector(".pair-hint");
      if (ph) ph.classList.add("is-gone");
      return;
    }
    const cls = art.classList.contains("art--chibi") ? "is-jump" : "is-pop";
    art.classList.remove(cls);
    void art.offsetWidth;
    art.classList.add(cls);
    burstHearts(x, y);
    const say = art.dataset.say;
    if (say && !art.querySelector(".say-bubble")) {
      const b = document.createElement("span");
      b.className = "say-bubble";
      b.textContent = say;
      art.appendChild(b);
      setTimeout(() => b.remove(), 2200);
    }
    const hint = document.querySelector(".art-hint");
    if (hint) hint.remove();
  });
});
const parallax = document.querySelector("[data-parallax]");
if (parallax && !reduceMotion && window.matchMedia("(hover: hover)").matches) {
  const layers = parallax.querySelectorAll("[data-depth]");
  document.addEventListener("mousemove", (e) => {
    const cx = (e.clientX / window.innerWidth - 0.5) * 2;
    const cy = (e.clientY / window.innerHeight - 0.5) * 2;
    layers.forEach((el) => {
      const d = Number(el.dataset.depth);
      el.style.setProperty("--px", (cx * d).toFixed(1) + "px");
      el.style.setProperty("--py", (cy * d).toFixed(1) + "px");
    });
  });
}
