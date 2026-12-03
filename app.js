// Text used by the script. Spanish pages load i18n-es.js first, which sets window.ES_DATA.
const L = (window.ES_DATA && window.ES_DATA.t) || {
  whereHelps: n => `Where AI helps ${n.toLowerCase()}`,
  example: "Example story", used: "What they used:",
  task: "Task", hoursWeek: "Hours / week", taskName: "Task name",
  hoursAria: "Hours per week for this task", pctAria: "Share that can be automated", remove: "Remove task",
  hours: " hours", days: " full workdays a year",
  underMonth: "under a month", month: " month", months: " months", noPayoff: "doesn't pay off yet"
};

const fmt = (n, d = 0) => n.toLocaleString("en-US", { maximumFractionDigits: d, minimumFractionDigits: d });
const num = el => Math.max(0, parseFloat(el.value) || 0);

/* ---------- Industry examples ---------- */
let INDUSTRIES = [
  {
    "id": "home-services",
    "icon": "🔧",
    "name": "Contractors & trades",
    "also": "Plumbing, HVAC, roofing, electrical, painting, remodeling, landscaping, cleaning, pest control, towing",
    "tasks": [
      "Answer every call 24/7, in English or Spanish, even when you're on a roof",
      "Text back every missed call within a minute, before they call the next company",
      "Follow up on every estimate on day 1, 3, 7 and 21 until they say yes or no",
      "Send emergencies straight to your phone and book the rest into Jobber or Housecall Pro",
      "Ask for a Google review after every paid job and remind customers who haven't paid"
    ],
    "story": {
      "title": "A plumbing company stops losing estimates it already gave",
      "who": "Example: family plumbing & heating company, 7 technicians",
      "body": "The owner gave plenty of water heater and repipe estimates, then got too busy to call anyone back. Now every estimate gets a friendly text in the customer's language on day 1, 3, 7 and 21, and calls the office misses get a text back within a minute. Every Monday the owner sees which estimates said yes and which jobs were booked.",
      "stats": [
        [
          "4 texts",
          "per estimate, in English or Spanish"
        ],
        [
          "~1 min",
          "to text back any missed call"
        ],
        [
          "1 job",
          "a month usually covers the fee"
        ]
      ],
      "tools": "Missed-call text-back, estimate follow-up, bilingual answering, weekly report"
    }
  },
  {
    "id": "auto",
    "icon": "🚗",
    "name": "Auto repair shops",
    "tasks": [
      "Follow up on every declined repair at 30, 60 and 90 days",
      "Answer “is my car ready?” calls so your advisor can sell",
      "Send status texts with photos, in English or Spanish",
      "Answer and book new customers when the front desk is busy",
      "Send service-due reminders and ask for reviews"
    ],
    "story": {
      "title": "A repair shop wins back the work customers put off",
      "who": "Example: independent shop, 5 bays",
      "body": "Customers kept saying “not today” to brakes and timing belts, and nobody followed up. Now every declined repair gets a friendly text at 30, 60 and 90 days, in the customer's language. Status updates go out by text, so the advisor spends less time on “is it ready?” calls and more time with customers at the counter.",
      "stats": [
        [
          "30·60·90",
          "day texts on every declined repair"
        ],
        [
          "EN/ES",
          "status texts customers can read"
        ],
        [
          "0",
          "new software for your advisor"
        ]
      ],
      "tools": "Declined-work follow-up, status texts, overflow answering, service reminders"
    }
  },
  {
    "id": "salons",
    "icon": "💈",
    "name": "Barbershops & salons",
    "tasks": [
      "Reply to Instagram and WhatsApp messages at any hour and send the booking link",
      "Text your waitlist when someone cancels and fill the chair",
      "Nudge regulars who are overdue at 5 to 8 weeks",
      "Send reminders so fewer people no-show",
      "Ask happy clients for a Google review"
    ],
    "story": {
      "title": "A barbershop stops losing clients in the DMs",
      "who": "Example: neighborhood barbershop, 4 chairs",
      "body": "Half the bookings came through Instagram and WhatsApp messages the barbers answered between cuts, or forgot to answer. Now every message gets a quick reply with the booking link, cancellations go out to a waitlist, and regulars get a nudge when they're overdue. The barbers keep cutting.",
      "stats": [
        [
          "24/7",
          "replies to Instagram and WhatsApp"
        ],
        [
          "5–8 wks",
          "rebooking nudge for each regular"
        ],
        [
          "1 chair",
          "filled a day can be worth $1,500+ a month"
        ]
      ],
      "tools": "Message replies, waitlist fill, rebooking nudges, review requests"
    }
  },
  {
    "id": "accounting",
    "icon": "📊",
    "name": "Tax preparers & bookkeepers",
    "tasks": [
      "Send each client their document checklist and reminders by text",
      "Collect documents through a secure upload link, not WhatsApp photos",
      "Answer common questions and book appointments after hours",
      "Send status updates like “your return was filed”",
      "Set it up in October, before the season starts"
    ],
    "story": {
      "title": "A tax office stops chasing documents by hand",
      "who": "Example: family tax and bookkeeping office, 3 preparers",
      "body": "Every season the office sent the same “we still need your W-2” message hundreds of times, and clients sent photos of documents through WhatsApp. Now each client gets a checklist and reminders in their language, uploads everything through a secure link, and gets a text when their return is filed.",
      "stats": [
        [
          "1 link",
          "secure upload instead of WhatsApp photos"
        ],
        [
          "Oct–Apr",
          "set up before the season"
        ],
        [
          "EN/ES",
          "reminders in the client's language"
        ]
      ],
      "tools": "Document reminders, secure upload link, after-hours booking, status texts"
    }
  },
  {
    "id": "real-estate",
    "icon": "🏡",
    "name": "Real estate agents",
    "tasks": [
      "Reply to every new lead within 5 minutes, day or night, in English or Spanish",
      "Set up the follow-up in the CRM you already pay for",
      "Write listing descriptions in both languages",
      "Follow up after open houses",
      "Never describe neighborhoods by who lives there (fair housing)"
    ],
    "story": {
      "title": "An agent answers every new lead in minutes",
      "who": "Example: independent agent with one assistant",
      "body": "Leads from listing sites and ads arrived at night and waited until morning. Now each one gets a reply within minutes in the buyer's language, a few simple questions, and a link to book a call. The follow-up runs inside the CRM the agent was already paying for.",
      "stats": [
        [
          "< 5 min",
          "reply to every new lead"
        ],
        [
          "EN/ES",
          "listing descriptions in both languages"
        ],
        [
          "0",
          "new CRM to learn"
        ]
      ],
      "tools": "Lead reply, CRM follow-up setup, bilingual listing descriptions"
    }
  }
];
if (window.ES_DATA) INDUSTRIES = window.ES_DATA.industries;

// Show the core market (home services) first
INDUSTRIES.unshift(...INDUSTRIES.splice(INDUSTRIES.findIndex(i => i.id === "home-services"), 1));

const tabsEl = document.getElementById("industry-tabs");
const panelEl = document.getElementById("industry-panel");

function renderIndustry(id) {
  const ind = INDUSTRIES.find(i => i.id === id);
  tabsEl.querySelectorAll(".tab").forEach(t => {
    const on = t.dataset.id === id;
    t.setAttribute("aria-selected", on);
    t.tabIndex = on ? 0 : -1;
  });
  const s = ind.story;
  panelEl.innerHTML = `
    <div class="panel-card">
      <h3>${L.whereHelps(ind.name)}</h3>
      ${ind.also ? `<p class="industry-also">${ind.also}</p>` : ""}
      <ul class="checklist">${ind.tasks.map(t => `<li>${t}</li>`).join("")}</ul>
    </div>
    <article class="panel-card story">
      <span class="story-tag">${L.example}</span>
      <h3>${s.title}</h3>
      <p class="story-who">${s.who}</p>
      <p>${s.body}</p>
      <div class="story-stats">
        ${s.stats.map(([n, l]) => `<div class="stat"><strong>${n}</strong><span>${l}</span></div>`).join("")}
      </div>
      <p class="tools-used"><strong>${L.used}</strong> ${s.tools}</p>
    </article>`;
}

if (tabsEl) {
INDUSTRIES.forEach((ind, i) => {
  const b = document.createElement("button");
  b.className = "tab";
  b.type = "button";
  b.setAttribute("role", "tab");
  b.dataset.id = ind.id;
  b.innerHTML = `<span aria-hidden="true">${ind.icon}</span>${ind.name}`;
  b.addEventListener("click", () => renderIndustry(ind.id));
  b.addEventListener("keydown", e => {
    if (e.key !== "ArrowRight" && e.key !== "ArrowLeft") return;
    const next = (i + (e.key === "ArrowRight" ? 1 : -1) + INDUSTRIES.length) % INDUSTRIES.length;
    renderIndustry(INDUSTRIES[next].id);
    tabsEl.children[next].focus();
  });
  tabsEl.appendChild(b);
});
renderIndustry(INDUSTRIES[0].id);
}

/* ---------- Time calculator ---------- */
// pct = typical share of the task AI tools can handle
let TASK_PRESETS = [
  { name: "Answering emails & messages", hours: 5, pct: 50 },
  { name: "Scheduling & appointment reminders", hours: 3, pct: 75 },
  { name: "Invoicing & payment follow-ups", hours: 2, pct: 60 },
  { name: "Data entry (receipts, orders, forms)", hours: 4, pct: 70 },
  { name: "Answering phone questions", hours: 4, pct: 50 },
  { name: "Social media posts", hours: 2, pct: 60 },
  { name: "Replying to online reviews", hours: 1, pct: 70 },
  { name: "Writing quotes & proposals", hours: 3, pct: 50 },
  { name: "Reports & bookkeeping prep", hours: 2, pct: 50 },
  { name: "Other task", hours: 1, pct: 30 }
];
if (window.ES_DATA) TASK_PRESETS = window.ES_DATA.tasks;
const STARTING_TASKS = [0, 1, 2, 3];

const taskList = document.getElementById("task-list");
const presetSel = document.getElementById("task-preset");
const peopleEl = document.getElementById("people");

if (taskList) {
TASK_PRESETS.forEach((p, i) => {
  const o = document.createElement("option");
  o.value = i; o.textContent = p.name;
  presetSel.appendChild(o);
});
}

let rowId = 0;
function addTask(preset) {
  const id = ++rowId;
  const row = document.createElement("div");
  row.className = "task-row";
  row.innerHTML = `
    <div class="task-name">
      <label class="mobile-label" for="tn${id}">${L.task}</label>
      <input type="text" id="tn${id}" value="${preset.name}" aria-label="${L.taskName}">
    </div>
    <div class="task-hours">
      <label class="mobile-label" for="th${id}">${L.hoursWeek}</label>
      <input type="number" id="th${id}" min="0" max="80" step="0.5" value="${preset.hours}" inputmode="decimal" aria-label="${L.hoursAria}">
    </div>
    <div class="task-pct">
      <input type="range" id="tp${id}" min="0" max="100" step="5" value="${preset.pct}" aria-label="${L.pctAria}">
      <output for="tp${id}">${preset.pct}%</output>
    </div>
    <button type="button" class="task-remove" aria-label="${L.remove}">×</button>`;
  row.querySelector("input[type=range]").addEventListener("input", e => {
    row.querySelector("output").textContent = e.target.value + "%";
  });
  row.querySelector(".task-remove").addEventListener("click", () => { row.remove(); calcTime(); });
  taskList.appendChild(row);
  calcTime();
}


let weeklyHoursSaved = 0;
function calcTime() {
  let saved = 0;
  taskList.querySelectorAll(".task-row").forEach(r => {
    const h = num(r.querySelector("input[type=number]"));
    const p = num(r.querySelector("input[type=range]")) / 100;
    saved += h * p;
  });
  saved *= Math.max(1, num(peopleEl));
  weeklyHoursSaved = saved;
  const year = saved * 48; // ~48 working weeks
  document.getElementById("t-week").textContent = fmt(saved, saved < 10 ? 1 : 0);
  document.getElementById("t-month").textContent = fmt(saved * 4.33) + L.hours;
  document.getElementById("t-year").textContent = fmt(year) + L.hours;
  document.getElementById("t-days").textContent = fmt(year / 8) + L.days;
}

if (taskList) {
taskList.addEventListener("input", calcTime);
peopleEl.addEventListener("input", calcTime);
document.getElementById("add-task").addEventListener("click", () => addTask(TASK_PRESETS[presetSel.value]));
STARTING_TASKS.forEach(i => addTask(TASK_PRESETS[i]));

document.getElementById("send-to-money").addEventListener("click", () => {
  document.getElementById("m-hours").value = Math.round(weeklyHoursSaved * 2) / 2;
  calcMoney();
  document.getElementById("money-calc").scrollIntoView({ behavior: "smooth" });
});
}

/* ---------- Money calculator ---------- */
const mIds = ["m-calls", "m-missed", "m-book", "m-job", "m-recover", "m-hours", "m-wage", "m-tools", "m-setup"];
const m = Object.fromEntries(mIds.map(id => [id, document.getElementById(id)]));
const money = n => (n < 0 ? "−$" : "$") + fmt(Math.abs(Math.round(n)));
const pct = id => num(m[id]) / 100;

function calcMoney() {
  ["m-missed", "m-book", "m-recover"].forEach(id => {
    document.getElementById(id + "-out").textContent = num(m[id]) + "%";
  });
  // calls/week × missed × would-book × won back × 4.33 weeks
  const jobsPerMonth = num(m["m-calls"]) * pct("m-missed") * pct("m-book") * pct("m-recover") * 4.33;
  const revenue = jobsPerMonth * num(m["m-job"]) * 12;
  const timeValue = num(m["m-hours"]) * num(m["m-wage"]) * 48;
  const tools = num(m["m-tools"]) * 12;
  const setup = num(m["m-setup"]);
  const net = timeValue + revenue - tools - setup;
  const monthlyGain = (timeValue + revenue - tools) / 12;

  document.getElementById("m-net").textContent = money(net);
  document.getElementById("m-jobs").textContent = fmt(jobsPerMonth, jobsPerMonth < 10 ? 1 : 0);
  document.getElementById("m-revenue").textContent = money(revenue);
  document.getElementById("m-time-value").textContent = money(timeValue);
  document.getElementById("m-tool-cost").textContent = money(-tools);
  document.getElementById("m-setup-cost").textContent = money(-setup);

  let payback = "—";
  if (monthlyGain > 0) {
    const months = setup / monthlyGain;
    payback = months < 1 ? L.underMonth : fmt(Math.ceil(months)) + (Math.ceil(months) === 1 ? L.month : L.months);
  } else if (timeValue + revenue > 0 || tools > 0) {
    payback = L.noPayoff;
  }
  document.getElementById("m-payback").textContent = payback;
}
mIds.forEach(id => m[id].addEventListener("input", calcMoney));
calcMoney();

/* ---------- Misc ---------- */
// Don't let the mouse wheel change a number or slider. Dropping focus
// lets the wheel scroll the page instead; typing and the arrows still work.
document.addEventListener("wheel", e => {
  const t = e.target;
  if (t.matches && t.matches('input[type="number"], input[type="range"]') && document.activeElement === t) t.blur();
}, { passive: true });

document.getElementById("year").textContent = new Date().getFullYear();
const toggle = document.querySelector(".nav-toggle");
const links = document.getElementById("nav-links");
toggle.addEventListener("click", () => {
  const open = links.classList.toggle("open");
  toggle.setAttribute("aria-expanded", open);
});
links.addEventListener("click", e => {
  if (e.target.tagName === "A") { links.classList.remove("open"); toggle.setAttribute("aria-expanded", false); }
});

// Remember an explicit language choice so we don't auto-switch it again.
document.querySelectorAll(".lang-switch a").forEach(a => a.addEventListener("click", () => {
  try { localStorage.setItem("msai-lang", a.getAttribute("hreflang")); } catch (e) {}
}));
