document.querySelectorAll(".pill").forEach(function (pill) {
  pill.addEventListener("click", function () {
    pill.setAttribute("aria-pressed", pill.getAttribute("aria-pressed") === "true" ? "false" : "true");
  });
});

var lang = "en";
var LABELS = { en: ["add to order ", "added "], ar: ["أضف للطلب ", "تمت الإضافة "] };
var menuEl = document.getElementById("menu");
var langBtn = document.getElementById("langBtn");

function setMenuLang(next) {
  lang = next;
  menuEl.lang = next;
  menuEl.dir = next === "ar" ? "rtl" : "ltr";
  menuEl.querySelectorAll("[data-en]").forEach(function (el) { el.textContent = el.dataset[next]; });
  menuEl.querySelectorAll(".add").forEach(function (b) { b.firstChild.textContent = LABELS[next][0]; });
  langBtn.textContent = next === "ar" ? "English" : "عربي";
  langBtn.setAttribute("aria-pressed", next === "ar" ? "true" : "false");
  langBtn.setAttribute("aria-label", next === "ar" ? "Switch menu language to English" : "Switch menu language to Arabic");
}
langBtn.addEventListener("click", function () { setMenuLang(lang === "en" ? "ar" : "en"); });

var cart = {};
var cartEl = document.getElementById("cart");
var emptyEl = document.getElementById("empty");
var totalEl = document.getElementById("total");

function renderCart() {
  var ids = Object.keys(cart), sum = 0;
  cartEl.innerHTML = "";
  ids.forEach(function (id) {
    var it = cart[id];
    sum += it.price * it.qty;
    var li = document.createElement("li");
    li.innerHTML = "<span></span><button aria-label=\"remove one\" data-d=\"-1\">−</button><b>" + it.qty +
      "</b><button aria-label=\"add one\" data-d=\"1\">+</button>";
    li.firstChild.textContent = it.name + " · $" + it.price * it.qty;
    li.querySelectorAll("button").forEach(function (b) {
      b.addEventListener("click", function () {
        it.qty += Number(b.dataset.d);
        if (it.qty <= 0) delete cart[id];
        renderCart();
      });
    });
    cartEl.appendChild(li);
  });
  emptyEl.hidden = ids.length > 0;
  totalEl.textContent = "$" + sum;
}

document.querySelectorAll(".add").forEach(function (btn) {
  btn.addEventListener("click", function () {
    var d = btn.dataset;
    cart[d.id] = cart[d.id] || { name: d.name, price: Number(d.price), qty: 0 };
    cart[d.id].qty += 1;
    renderCart();
    btn.firstChild.textContent = LABELS[lang][1];
    setTimeout(function () { btn.firstChild.textContent = LABELS[lang][0]; }, 900);
  });
});

function handle(formId, msgId, check, done) {
  var form = document.getElementById(formId), msg = document.getElementById(msgId);
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var err = check(form);
    msg.textContent = err || done(form);
    if (!err) form.reset();
  });
}

handle("orderForm", "orderMsg", function (f) {
  if (!Object.keys(cart).length) return "add something to your order first.";
  if (!f.name.value.trim() || !f.phone.value.trim()) return "please enter your name and phone.";
}, function (f) {
  var n = f.name.value.trim();
  cart = {}; renderCart();
  return "thanks " + n + ", your order is on the grill!";
});

handle("contactForm", "contactMsg", function (f) {
  if (!/^\S+@\S+\.\S+$/.test(f.email.value)) return "please enter a valid email.";
  if (!f.msg.value.trim()) return "please write a message.";
}, function () { return "message sent. we’ll get back to you soon."; });

renderCart();

(function () {
  var burger = document.getElementById("burger");
  if (!burger) return;
  for (var i = 0; i < 10; i++) {
    var d = document.createElement("span");
    d.className = "juice";
    var a = Math.random() * Math.PI * 2, r = 0.25 + Math.random() * 0.4;
    d.style.cssText = "--px:" + (Math.cos(a) * r).toFixed(2) + ";--py:" + (-0.05 + Math.sin(a) * r * 0.7).toFixed(2) +
      ";--s:" + (0.015 + Math.random() * 0.03).toFixed(3) + ";--r:" + Math.round(Math.random() * 120 - 60) + "deg;--i:" + (i + 3);
    burger.appendChild(d);
  }
  function setOpen(on) {
    burger.classList.toggle("open", on);
    burger.setAttribute("aria-pressed", on ? "true" : "false");
  }
  burger.addEventListener("click", function () { setOpen(!burger.classList.contains("open")); });
  burger.addEventListener("keydown", function (e) {
    if (e.key === "Enter" || e.key === " ") { e.preventDefault(); setOpen(!burger.classList.contains("open")); }
  });
  setTimeout(function () { setOpen(true); }, 700);
})();