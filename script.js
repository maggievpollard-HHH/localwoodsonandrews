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

const industries = document.querySelector(".industry-menu");
if (industries) {
  function closeDropdown(event) {
    if (!industries.contains(event.target)) industries.open = false;
  }
  document.addEventListener("click", closeDropdown);
  document.addEventListener("focusin", closeDropdown);
  document.addEventListener("keydown", (event) => {
    if (event.key !== "Escape") return;
    if (industries.open) {
      industries.open = false;
      industries.querySelector("summary").focus();
    } else if (primaryNav.classList.contains("open")) {
      menuToggle.click();
      menuToggle.focus();
    }
  });
}

if (contactForm) {
  contactForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    const button = contactForm.querySelector("button[type=submit]");
    if (button.disabled) return;
    const status = contactForm.querySelector('[role="status"]');
    button.disabled = true;
    status.textContent = "Sending your request…";
    try {
      const response = await fetch(contactForm.action, {
        method: "POST", body: new FormData(contactForm),
        headers: { Accept: "application/json" }
      });
      if (!response.ok) throw new Error("Submission failed");
      track("contact_success");
      window.location.assign("/thank-you.html");
    } catch {
      status.textContent = "We couldn’t send your request. Please retry or email joe.pollard@woodsonandrews.com.";
      button.disabled = false;
    }
  });
}

// Allow only predefined labels. Never copy URL strings, form values or amounts
// into events. A future tag manager can consume the existing data layer.
function track(event, resource) {
  const entry = { event };
  if (["salon", "contractor", "trades", "seasonal", "practice"].includes(resource)) {
    entry.resource = resource;
  }
  const industry = location.pathname.split("/")[2];
  if (location.pathname.startsWith("/industries/") &&
      ["beauty-wellness-aesthetics", "construction-contractors", "hvac-plumbing-electrical",
        "landscaping-lawn-care", "dental-healthcare"].includes(industry)) {
    entry.industry = industry;
  }
  if (Array.isArray(inquiryCampaign)) {
    const allowed = [
      ["google", "google_business", "gbp", "facebook", "linkedin", "reddit", "email", "outreach", "referral_partner"],
      ["social", "organic", "email", "referral", "cpc"],
      ["financial_review", "industry_resources", "job_costing_checklist", "quickbooks_cleanup"]
    ];
    campaignFields.forEach((key, i) => {
      if (allowed[i].includes(inquiryCampaign[i])) entry[key] = inquiryCampaign[i];
    });
  }
  try {
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push(entry);
  } catch {
    // A broken analytics integration must never prevent navigation.
  }
}

if (location.pathname.startsWith("/industries/") && location.pathname.split("/")[2]) {
  track("industry_visit");
}
document.addEventListener("click", event => {
  const link = event.target.closest("a");
  if (!link) return;
  if (link.hasAttribute("download")) track("resource_download", link.pathname.split("/")[2]);
  else if (link.protocol === "tel:") track("phone_click");
  else if (link.protocol === "mailto:") track("email_click");
  else if (link.pathname === "/financial-health-review/" || link.hash === "#contact") {
    track("consultation_click");
  }
});
