// Monetary inputs are dollars. Round labor charges to cents.
const cents = value => Math.round(value * 100) / 100;
const margin = (profit, sales) => sales ? profit / sales * 100 : null;
const calculations = {
  salon([chairs, occupied, rent, overhead, supplies]) {
    if (occupied > chairs) throw Error("Rented chairs cannot exceed available chairs.");
    const revenue = occupied * rent;
    const contribution = rent - supplies;
    const needed = contribution > 0 ? Math.ceil(Math.round(overhead * 100) / Math.round(contribution * 100)) : null;
    return {
      "Monthly rental income": revenue,
      "Monthly operating profit": revenue - overhead - occupied * supplies,
      "Break-even chairs": !overhead ? "0" : needed && needed <= chairs ? String(needed) : "Beyond capacity"
    };
  },
  contractor([base, changes, labor, materials, subs, equipment, overhead]) {
    const sales = base + changes;
    if (sales < 0) throw Error("Credits cannot exceed the original contract.");
    const gross = sales - labor - materials - subs - equipment;
    return {"Approved revenue": sales, "Gross profit": gross, "Job profit after overhead": gross - overhead,
      "Job margin %": margin(gross - overhead, sales)};
  },
  trades([sales, hours, rate, parts, other, overhead]) {
    const labor = Math.round(Math.round(hours * 100) * Math.round(rate * 100) / 100) / 100;
    const profit = sales - labor - parts - other - overhead;
    return {"Loaded labor cost": labor, "Job profit": profit, "Job margin %": margin(profit, sales)};
  },
  seasonal([start, ...months]) {
    let balance = start, low = start;
    const results = {};
    for (let i = 0; i < months.length; i += 2) {
      balance = cents(balance + months[i] - months[i+1]);
      low = Math.min(low, balance);
      results["Month " + (i/2+1) + " ending cash"] = balance;
    }
    results["Extra starting cash to avoid a negative month-end"] = Math.max(0, -low);
    return results;
  }
};

if (typeof module !== "undefined") module.exports = calculations;
if (typeof document !== "undefined") {
  const tool = document.querySelector("[data-tool]");
  const id = tool.dataset.tool;
  const inputs = [...tool.querySelectorAll("input")];
  const output = tool.querySelector("output");
  const dollars = new Intl.NumberFormat("en-US", {style:"currency", currency:"USD"});
  function update() {
    output.replaceChildren();
    if (id === "practice") {
      const done = inputs.filter(input => input.checked).length;
      output.textContent = done + " of " + inputs.length + " checks complete";
      return done === inputs.length;
    }
    if (!inputs.every(input => input.validity.valid)) {
      output.textContent = "Complete each field within its allowed range. Use up to two decimals for amounts and whole numbers for chairs.";
      return false;
    }
    try {
      const results = calculations[id](inputs.map(input => input.valueAsNumber));
      for (const [label, value] of Object.entries(results)) {
        const line = document.createElement("span");
        const formatted = typeof value === "string" ? value : value === null ? "Undefined at zero revenue" :
          label.endsWith("%") ? value.toFixed(2) + "%" : dollars.format(cents(value));
        line.textContent = label + " · " + formatted;
        output.append(line);
      }
      return true;
    } catch (error) {
      output.textContent = error.message;
      return false;
    }
  }
  update();
  tool.addEventListener("input", update);
  tool.addEventListener("reset", () => setTimeout(update));
  tool.addEventListener("submit", event => {
    event.preventDefault();
    if (update()) {
      output.focus();
      track(id === "practice" ? "checklist_complete" : "calculator_complete", id);
    }
  });
}
