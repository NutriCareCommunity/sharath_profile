(() => {
  "use strict";
  const toggle = document.querySelector(".menu-toggle");
  const nav = document.querySelector(".main-nav");

  if (toggle && nav) {
    toggle.addEventListener("click", () => {
      const isOpen = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(isOpen));
    });
    nav.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => {
        nav.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
      });
    });
  }

  const form = document.querySelector(".contact-form");
  if (form) {
    form.addEventListener("submit", (event) => {
      const email = form.querySelector('input[name="email"]');
      const message = form.querySelector('textarea[name="message"]');
      if (!form.reportValidity() || (message && message.value.trim().length < 10)) {
        event.preventDefault();
        if (message && message.value.trim().length < 10) {
          message.setCustomValidity("Please enter at least 10 characters.");
          message.reportValidity();
          message.addEventListener("input", () => message.setCustomValidity(), { once: true });
        }
      }
    });
  }
})();