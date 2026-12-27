// The line player: shows the real log of a demo run, one step at a time.
const tickets = JSON.parse(document.getElementById("runs").textContent);
const stations = [...document.querySelectorAll(".stations li")];
const log = document.querySelector(".log");
const outcome = document.querySelector(".outcome");
const buttons = [...document.querySelectorAll(".reports button")];
const still = matchMedia("(prefers-reduced-motion: reduce)");
let timer;

function light(name) {
  const station = stations.find((s) => s.dataset.at === name);
  station.classList.add("on");
  return station;
}

function step(ticket, i) {
  if (i === ticket.log.length) {
    outcome.textContent = ticket.outcome;
    return;
  }
  const { stage, at, text, bad } = ticket.log[i];
  const row = document.createElement("li");
  row.classList.add([...light(at).classList].find((c) => c !== "on"));
  const name = document.createElement("b");
  name.textContent = stage;
  const words = document.createElement("span");
  words.textContent = text;
  words.classList.toggle("bad", bad);
  row.append(name, words);
  log.append(row);
  if (still.matches) step(ticket, i + 1);
  else timer = setTimeout(step, 550, ticket, i + 1);
}

function play(index) {
  clearTimeout(timer);
  stations.forEach((s) => s.classList.remove("on"));
  buttons.forEach((b, i) => b.setAttribute("aria-pressed", i === index));
  log.replaceChildren();
  outcome.textContent = "";
  step(tickets[index], 0);
}

buttons.forEach((button, i) => button.addEventListener("click", () => play(i)));
requestAnimationFrame(() => play(0));

// The calculator.
const [reports, each] = document.querySelectorAll(".calc input");
const money = new Intl.NumberFormat("en-US", { style: "currency", currency: "USD" });
function count() {
  const total = Math.max(0, reports.value * each.value);
  document.getElementById("month").textContent = money.format(total);
  document.getElementById("opus").textContent = money.format(total * document.querySelector(".calc").dataset.ratio);
}
[reports, each].forEach((input) => input.addEventListener("input", count));
count();
