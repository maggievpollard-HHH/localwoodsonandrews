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
  const note = tool.querySelector(".interpretation");
  function explain(values, results) {
    const amounts = Object.values(results);
    const money = n => dollars.format(cents(n));
    if (id === "seasonal") {
      const balances = amounts.slice(0, -1);
      const low = Math.min(...balances);
      const month = balances.indexOf(low) + 1;
      return (low < 0
        ? `An extra ${money(-low)} at the start would cover the deepest month-end gap, in month ${month}.`
        : `Your lowest month-end balance is ${money(low)} in month ${month}.`) +
        " Check whether payroll comes due before customer payments that month.";
    }
    if (id === "salon") {
      const [chairs, occupied, rent, fixed, supplies] = values;
      if (!chairs) return "Enter the number of chairs you can rent to test your capacity.";
      if (rent <= supplies) return "Each rental brings in no more than its variable costs. Review the rent and supplies per chair before adding renters.";
      const required = Number(amounts[2]);
      if (!Number.isFinite(required)) return `Even at full occupancy, monthly costs exceed rent by ${money(fixed - chairs * (rent - supplies))}.`;
      const gap = required - occupied;
      if (gap > 0) return `You need ${gap} more rented ${gap === 1 ? "chair" : "chairs"} to cover monthly costs at this rent.`;
      if (!occupied) return "With no fixed costs, each rented chair adds " + money(rent - supplies) + " per month.";
      const after = cents(amounts[1] - rent + supplies);
      return `One more vacancy would leave a monthly ${after < 0 ? "loss" : "profit"} of ${money(Math.abs(after))}. Compare that with the typical time it takes to fill a chair.`;
    }
    const profit = cents(amounts.at(-2));
    if (amounts.at(-1) === null) return "Revenue is zero, so a percentage margin cannot be calculated. Check the revenue entry first.";
    if (profit < 0) return `You need ${money(-profit)} more revenue to break even at these costs. ` +
      (id === "trades" ? "Check return trips and parts against the ticket." : "Check remaining costs and whether extra work has been approved.");
    if (!profit) return "Revenue just covers the costs entered. Any additional cost would put this job at a loss.";
    if (id === "contractor") return `You have ${money(profit)} left after overhead. A cost overrun of that amount would use up the job’s profit. Check outstanding supplier bills before committing these funds.`;
    const after = cents(profit - values[2]);
    return `One extra unbilled technician hour would leave a ${after < 0 ? "loss" : "profit"} of ${money(Math.abs(after))}, assuming no extra parts or travel costs.`;
  }
  function update() {
    note.textContent = "";
    output.replaceChildren();
    if (id === "practice") {
      const done = inputs.filter(input => input.checked).length;
      output.textContent = done + " of " + inputs.length + " checks complete";
      note.textContent = done === inputs.length ? "All eight items reviewed. Assign a follow-up date to any discrepancies before the next close." :
        "Next up · " + inputs.find(input => !input.checked).parentElement.textContent.trim();
      return done === inputs.length;
    }
    if (!inputs.every(input => input.validity.valid)) {
      output.textContent = "Complete each field within its allowed range. Use up to two decimals for amounts and whole numbers for chairs.";
      return false;
    }
    try {
      const values = inputs.map(input => input.valueAsNumber);
      const results = calculations[id](values);
      note.textContent = explain(values, results);
      for (const [label, value] of Object.entries(results)) {
        const line = document.createElement("span");
        const formatted = typeof value === "string" ? value : value === null ? "Undefined at zero revenue" :
          label.endsWith("%") ? value.toFixed(2) + "%" : dollars.format(cents(value));
        const figure = document.createElement("strong");
        figure.textContent = formatted;
        line.append(label + " · ", figure);
        output.append(line);
      }
      return true;
    } catch (error) {
      output.textContent = error.message;
      return false;
    }
  }
  update();
  tool.addEventListener("input", () => {
    const valid = update();
    rememberTool(id, id === "practice" && valid ? "completed" : "edited");
  });
  tool.addEventListener("reset", () => setTimeout(update));
  tool.addEventListener("submit", event => {
    event.preventDefault();
    if (update()) {
      if (referral.status === "edited") rememberTool(id, "completed");
      output.focus();
      track(id === "practice" ? "checklist_complete" : "calculator_complete", id);
    }
  });
}
