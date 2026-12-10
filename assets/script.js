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
const PROTECTED = "img.gallery-img, img.goods-img, .lightbox img";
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
