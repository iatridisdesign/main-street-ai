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
    id: "restaurants", icon: "🍽️", name: "Restaurants & cafés",
    tasks: [
      "Answer phone and website questions about hours, menu and allergies",
      "Take reservations and catering inquiries around the clock",
      "Reply to online reviews in your own voice",
      "Write weekly specials posts for social media",
      "Turn supplier invoices into a simple cost spreadsheet"
    ],
    story: {
      title: "A family diner stops missing calls at dinner rush",
      who: "Family-owned diner, 14 employees",
      body: "During the evening rush nobody could get to the phone, so calls about takeout and large tables went unanswered. An AI phone assistant now answers common questions, takes catering requests and texts the details to the manager. The owner also uses AI to draft review replies on Sunday mornings in ten minutes instead of an hour.",
      stats: [["6 hrs", "saved each week"], ["~40", "calls answered per week that used to ring out"], ["$90", "per month in tools"]],
      tools: "AI phone answering, review reply drafts, social post writer"
    }
  },
  {
    id: "retail", icon: "🛍️", name: "Retail shops",
    tasks: [
      "Write product descriptions for your online store",
      "Answer “Do you have this in stock?” messages",
      "Draft the weekly email newsletter",
      "Spot which items are selling slowly",
      "Create signs, flyers and holiday promotions"
    ],
    story: {
      title: "A gift shop gets its online store finished",
      who: "Independent gift & home shop, 4 employees",
      body: "The owner had 300 products waiting to be listed online because writing descriptions took forever. Using AI, she now snaps a photo, adds a few notes, and gets a ready-to-edit description in seconds. A chat assistant on the website answers stock and shipping questions after hours.",
      stats: [["300", "products listed in two weekends"], ["5 hrs", "saved each week"], ["18%", "more online orders after 3 months"]],
      tools: "Product description writer, website chat assistant, newsletter drafts"
    }
  },
  {
    id: "home-services", icon: "🔧", name: "Plumbing, HVAC & roofing",
    tasks: [
      "Answer every call 24/7, including nights and weekends",
      "Text back missed callers within a minute, before they call a competitor",
      "Book jobs straight into Jobber, Housecall Pro or your calendar",
      "Send emergencies (no heat, burst pipe, roof leak) to the on-call tech",
      "Follow up on quotes and ask happy customers for reviews"
    ],
    story: {
      title: "A plumbing company stops losing after-hours calls",
      who: "Example: family plumbing & heating company, 7 technicians",
      body: "After 5 p.m. every call went to voicemail, and almost nobody left a message. Now an AI assistant answers, tells callers it's an AI, asks what's wrong and where they are, and books routine jobs for the morning. Burst pipes and no-heat calls are texted straight to the on-call tech. Every Monday the owner gets a one-page report of calls answered and jobs booked.",
      stats: [["0", "after-hours calls sent to voicemail"], ["~1 min", "to text back any missed call"], ["1 job", "a month covers the fee"]],
      tools: "AI call answering, missed-call text-back, job booking, weekly report"
    }
  },
  {
    id: "salons", icon: "💇", name: "Salons & spas",
    tasks: [
      "Book, move and confirm appointments by text",
      "Fill last-minute cancellations from a waitlist",
      "Send “time for your next visit” reminders",
      "Write posts showing off recent work",
      "Answer pricing and service questions"
    ],
    story: {
      title: "A salon fills its cancellations automatically",
      who: "Hair salon, 6 stylists",
      body: "Front-desk time was eaten up by rescheduling texts. An AI booking assistant now handles changes by text, and when someone cancels it offers the slot to clients on a waitlist. Stylists spend less time on their phones between clients.",
      stats: [["7 hrs", "of front-desk time saved weekly"], ["70%", "of cancellations re-filled"], ["$45", "per month in tools"]],
      tools: "Text booking assistant, waitlist automation, rebooking reminders"
    }
  },
  {
    id: "medical", icon: "🦷", name: "Dental & medical offices",
    tasks: [
      "Send appointment reminders and confirmations",
      "Help patients fill out forms before they arrive",
      "Draft answers to common billing and insurance questions",
      "Summarize notes for staff (with privacy-approved tools)",
      "Recall patients who are due for a checkup"
    ],
    story: {
      title: "A dental office cuts no-shows and phone tag",
      who: "Two-dentist family practice, 9 staff",
      body: "Using a privacy-compliant patient messaging tool, the office now sends friendly reminders, lets patients confirm by text, and sends forms ahead of time. The front desk spends less time on the phone and more time with the people in the waiting room.",
      stats: [["−35%", "fewer no-shows"], ["10 hrs", "of phone time saved weekly"], ["5 min", "faster check-in"]],
      tools: "HIPAA-compliant reminders, digital intake forms, recall campaigns"
    }
  },
  {
    id: "accounting", icon: "📊", name: "Bookkeeping & accounting",
    tasks: [
      "Read receipts and invoices and enter them for you",
      "Sort transactions into the right categories",
      "Chase clients for missing documents",
      "Draft plain-English summaries of monthly numbers",
      "Answer routine client emails"
    ],
    story: {
      title: "A bookkeeper gets through tax season without weekends",
      who: "Solo bookkeeper with 40 small-business clients",
      body: "Most of the job was typing numbers from receipts. AI now reads receipts and bank statements and suggests categories; she checks and approves them. Automatic reminders collect missing paperwork, so she isn't sending the same email forty times.",
      stats: [["12 hrs", "saved each week in busy season"], ["8", "new clients taken on"], ["0", "weekends worked in April"]],
      tools: "Receipt reading, transaction categorizing, document reminders"
    }
  },
  {
    id: "real-estate", icon: "🏡", name: "Real estate",
    tasks: [
      "Write listing descriptions from your notes",
      "Reply to new leads within minutes, day or night",
      "Keep in touch with past clients",
      "Summarize long documents and inspection reports",
      "Create social posts for new listings and open houses"
    ],
    story: {
      title: "An agent answers every new lead in under 5 minutes",
      who: "Independent agent with one assistant",
      body: "Leads from listing sites often waited hours for a reply — and went with another agent. An AI assistant now replies right away, asks a few qualifying questions and books a call on the agent's calendar. Listing descriptions that took an hour now take ten minutes.",
      stats: [["< 5 min", "reply to new leads"], ["6 hrs", "saved each week"], ["2", "extra closings in 6 months"]],
      tools: "Lead response assistant, listing writer, client check-in emails"
    }
  },
  {
    id: "auto", icon: "🚗", name: "Auto repair",
    tasks: [
      "Explain repairs to customers in plain language",
      "Send “your car is ready” and service-due texts",
      "Answer calls about hours, pricing and availability",
      "Look up repair information faster",
      "Ask for reviews after each visit"
    ],
    story: {
      title: "A repair shop keeps customers updated without phone calls",
      who: "Independent auto shop, 5 bays",
      body: "Service writers spent hours calling customers with updates. Now the shop sends automatic texts with photos and a plain-English explanation of what needs fixing and why. Customers approve work by text, and service-due reminders bring them back.",
      stats: [["9 hrs", "of phone calls saved weekly"], ["+22%", "approved repairs"], ["4.8★", "average review rating"]],
      tools: "Customer update texts, repair explanations, service reminders"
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
