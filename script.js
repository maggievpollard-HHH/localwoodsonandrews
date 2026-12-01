const menuToggle = document.querySelector(".menu-toggle");
const primaryNav = document.querySelector(".primary-nav");

if (menuToggle && primaryNav) {
  menuToggle.addEventListener("click", () => {
    const isOpen = primaryNav.classList.toggle("open");
    menuToggle.setAttribute("aria-expanded", isOpen);
  });

  primaryNav.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => {
      primaryNav.classList.remove("open");
      menuToggle.setAttribute("aria-expanded", "false");
    });
  });
}

const year = document.querySelector("#year");

if (year) {
  year.textContent = new Date().getFullYear();
}

document.querySelectorAll('a[href="#contact"]').forEach((link) => {
  link.addEventListener("click", (event) => {
    event.preventDefault();

    const contactSection = document.getElementById("contact");

    if (contactSection) {
      contactSection.scrollIntoView({
        behavior: "smooth",
        block: "start"
      });
    }
  });
});

const campaignFields = ["utm_source", "utm_medium", "utm_campaign"];
const shareParameters = new URLSearchParams(window.location.search);
const shareCampaign = campaignFields.map((field) => shareParameters.get(field));
const validCampaignValue = (value) => /^[a-z0-9_-]{1,64}$/i.test(value || "");
const contactForm = document.querySelector("#contact-form");

let inquiryCampaign = shareCampaign;
try {
  if (shareCampaign.every(validCampaignValue)) {
    sessionStorage.setItem("wa-inquiry-campaign", JSON.stringify(shareCampaign));
  } else {
    inquiryCampaign = JSON.parse(sessionStorage.getItem("wa-inquiry-campaign"));
  }
} catch {
  // Keep the contact form usable when session storage is unavailable.
}

if (contactForm && Array.isArray(inquiryCampaign) &&
    inquiryCampaign.length === campaignFields.length && inquiryCampaign.every(validCampaignValue)) {
  campaignFields.forEach((field, index) => {
    const input = document.createElement("input");
    input.type = "hidden";
    input.name = field;
    input.value = inquiryCampaign[index];
    contactForm.append(input);
  });
}
