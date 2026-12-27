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

// The readiness check.
const ticks = [...document.querySelectorAll(".ticks input")];
const verdicts = {
  base: ["Fix the basics first", "Start with the ones you left empty near the top. They're worth doing even if you never use an agent."],
  owner: ["Find the owner first", "A factory nobody owns turns into a pile of half good pull requests. Free up the right person, then start."],
  volume: ["You may not need a whole line", "With few small fixes, giving developers a coding agent is probably enough for now."],
  place: ["Almost there", "Pick one place for all bugs and move everything there. Then start."],
};
function judge() {
  const missing = Object.keys(verdicts).find((fix) => ticks.some((t) => t.dataset.fix === fix && !t.checked));
  const none = ticks.every((t) => !t.checked);
  const [title, words] = none ? ["Tick what's true", "Your answer shows up here."]
    : verdicts[missing] || ["You're ready", "Choose the product, name the owner, and start week one."];
  document.querySelector(".verdict b").textContent = title;
  document.querySelector(".verdict p").textContent = words;
}
ticks.forEach((t) => t.addEventListener("change", judge));
judge();

// The calculator. Same formula as guide/09-cost-and-budget.md.
const form = document.querySelector(".calc");
const money = new Intl.NumberFormat("en-US", { style: "currency", currency: "USD", maximumFractionDigits: 0 });
const show = (id, value) => { document.getElementById(id).textContent = value; };
function count() {
  const v = Object.fromEntries([...new FormData(form)].map(([name, value]) => [name, Number(value)]));
  const hours = v.fixes * (v.hand - v.review);
  const agents = v.reports * v.agent;
  const owner = v.owner * v.rate;
  const net = hours * v.rate - agents - owner;
  show("net", money.format(Math.abs(net)));
  show("netlabel", net >= 0 ? "ahead each month" : "behind each month");
  show("hours", Math.round(hours));
  show("worth", money.format(hours * v.rate));
  show("agents", money.format(agents));
  show("ownercost", money.format(owner));
}
form.addEventListener("input", count);
form.addEventListener("submit", (event) => event.preventDefault());
count();
