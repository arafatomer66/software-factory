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
const bangla = document.documentElement.lang === "bn";
const words = bangla ? {
  empty: ["যেটা সত্যি সেটায় টিক দিন", "উত্তর এখানে আসবে।"],
  ready: ["আপনি তৈরি", "Product বাছুন, owner এর নাম ঠিক করুন, আর প্রথম সপ্তাহ শুরু করুন।"],
  ahead: "প্রতি মাসে লাভ", behind: "প্রতি মাসে লোকসান",
} : {
  empty: ["Tick what's true", "Your answer shows up here."],
  ready: ["You're ready", "Choose the product, name the owner, and start week one."],
  ahead: "ahead each month", behind: "behind each month",
};
// In the order they should be fixed.
const verdicts = bangla ? {
  base: ["আগে গোড়ার কাজগুলো করুন", "উপরের দিকে যেগুলো খালি, সেগুলো দিয়ে শুরু করুন। কখনো agent ব্যবহার না করলেও এগুলো কাজে লাগবে।"],
  owner: ["আগে owner খুঁজুন", "যে factory র মালিক নেই, সেটা আধাখেঁচড়া pull request এর স্তূপ হয়ে যায়। ঠিক মানুষটার সময় বের করে তারপর শুরু করুন।"],
  volume: ["পুরো লাইন হয়তো লাগবে না", "ছোট fix কম থাকলে আপাতত developer দের একটা coding agent দিলেই চলবে।"],
  place: ["প্রায় হয়ে গেছে", "একটা জায়গা বেছে সব bug সেখানে আনুন। তারপর শুরু করুন।"],
} : {
  base: ["Fix the basics first", "Start with the ones you left empty near the top. They're worth doing even if you never use an agent."],
  owner: ["Find the owner first", "A factory nobody owns turns into a pile of half good pull requests. Free up the right person, then start."],
  volume: ["You may not need a whole line", "With few small fixes, giving developers a coding agent is probably enough for now."],
  place: ["Almost there", "Pick one place for all bugs and move everything there. Then start."],
};
function judge() {
  const missing = Object.keys(verdicts).find((fix) => ticks.some((t) => t.dataset.fix === fix && !t.checked));
  const none = ticks.every((t) => !t.checked);
  const [title, advice] = none ? words.empty : verdicts[missing] || words.ready;
  document.querySelector(".verdict b").textContent = title;
  document.querySelector(".verdict p").textContent = advice;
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
  show("netlabel", net >= 0 ? words.ahead : words.behind);
  show("hours", Math.round(hours));
  show("worth", money.format(hours * v.rate));
  show("agents", money.format(agents));
  show("ownercost", money.format(owner));
}
form.addEventListener("input", count);
form.addEventListener("submit", (event) => event.preventDefault());
count();
