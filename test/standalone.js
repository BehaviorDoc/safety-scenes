// Tests the page where Claude's shared data isn't available:
//  1. a plain web host (no window.claude): sessions save on the device,
//  2. the Claude page opened signed out (claude.use("db") gives null): same,
//  3. a browser with no usable storage: the page still runs and says nothing is kept.
// Also checks the CSV export and the backup round trip between two devices.
const { JSDOM } = require("jsdom");
const fs = require("fs");
const dir = process.argv[2];
const html = fs.readFileSync(dir + "/index.html", "utf8");
const scenes = JSON.parse(fs.readFileSync(dir + "/scenes.json", "utf8"));
const sleep = ms => new Promise(r => setTimeout(r, ms));
const check = (ok, what) => { if (!ok) throw new Error("check failed: " + what); };

function open(url, extra){
  const dom = new JSDOM(html, { url, runScripts: "dangerously", pretendToBeVisual: true, beforeParse(w){
    w.fetch = async () => ({ json: async () => scenes });
    w.HTMLDialogElement.prototype.showModal = function(){ this.open = true; };
    w.HTMLDialogElement.prototype.close = function(){ this.open = false; };
    if (extra) extra(w);
  }});
  const w = dom.window, d = w.document;
  const errors = []; w.addEventListener("error", e => errors.push(e.message));
  return { w, d, errors, $: s => d.querySelector(s), $$: s => [...d.querySelectorAll(s)] };
}
async function runCardSession(p, learner, rbt, n){
  const { $, $$ } = p;
  $('.modecard[data-mode="card"]').click(); $('#optCount button[data-v="5"]').click();
  $("#learner").value = learner; if (rbt != null) $("#rbtName").value = rbt; $("#startBtn").click();
  for (let t = 0; t < n; t++){
    $$("#cvScores .scorerow")[0].querySelector('[data-v="+"]').click();
    $$("#cvScores .scorerow")[1].querySelector('[data-v="P"]').click();
    $$("#cvScores .scorerow")[2].querySelector('[data-v="-"]').click();
    [...$$("#cvScores .btn.primary")].pop().click(); await sleep(10);
  }
  if ($("#doneView").classList.contains("hidden")) $$("#cardView [data-end]")[0].click();
  await sleep(30);
}

(async () => {
  // 1. Plain web host
  const a = open("https://safety.test/");
  await sleep(60);
  check(a.$$("#deck .thumb").length === 36, "36 scenes");
  check(/this device/.test(a.$("#dbBanner").textContent) && !a.$("#dbBanner").classList.contains("hidden"), "device banner");
  check(!a.$("#rbtWrap").classList.contains("hidden"), "RBT name field shown");
  await runCardSession(a, "test-001", "Test RBT A", 5);
  check(!a.$("#doneView").classList.contains("hidden"), "session finished");
  check(/Saved on this device/.test(a.$("#doneSaved").textContent), "saved note: " + a.$("#doneSaved").textContent);
  const stored = JSON.parse(a.w.localStorage.getItem("ss-sessions"));
  const rec = Object.values(stored)[0];
  check(Object.keys(stored).length === 1 && rec.trials.length === 5 && rec.rbtName === "Test RBT A" && rec.learner === "TEST-001", "stored record");
  check(JSON.parse(a.w.localStorage.getItem("ss-setup")).rbt === "Test RBT A", "RBT name remembered");
  a.d.querySelector('.tabs button[data-tab="data"]').click(); await sleep(20);
  check(a.$("#dataLearner").value === "TEST-001", "data tab learner");
  check(!a.$("#exportRow").classList.contains("hidden"), "export row shown");
  const csv = a.w.eval("buildCsv()").trim().split("\r\n");
  check(csv.length === 6 && csv[0].startsWith("session_id,date,learner") && csv[1].includes(",TEST-001,card,Test RBT A,"), "csv");
  check(csv[1].split(",").slice(9, 15).join(",") === "+,,P,Prompt,-,", "csv scores: " + csv[1]);
  // a formula-looking learner code is neutralised in the CSV
  check(a.w.eval('csvCell("=HYPERLINK(1)")') === "'=HYPERLINK(1)", "csv formula guard");
  console.log("web host: saved", rec.trials.length, "trials by", rec.rbtName, "| csv rows", csv.length - 1);

  // Backup from device A, load on device B
  const backup = JSON.stringify({ app: "safety-scenes", version: 1, sessions: stored });
  const b = open("https://safety.test/");
  await sleep(60);
  await runCardSession(b, "test-002", "Test RBT B", 2);
  const added = b.w.eval(`db.merge(${backup}.sessions)`);
  await sleep(20);
  const learners = b.$$("#dataLearner option").map(o => o.value).join(",");
  check(added === 1 && learners === "TEST-001,TEST-002", "backup merge: " + added + " " + learners);
  check(b.w.eval(`db.merge(${backup}.sessions)`) === 0, "second merge adds nothing");
  console.log("backup: merged", added, "| learners now", learners);

  // 2. Claude page opened signed out
  const c = open("https://claude.test/", w => { w.claude = { use: async () => null }; });
  await sleep(60);
  check(/this device/.test(c.$("#dbBanner").textContent), "signed-out Claude page uses device");
  await runCardSession(c, "x-1", "", 1);
  check(Object.keys(JSON.parse(c.w.localStorage.getItem("ss-sessions"))).length === 1, "signed-out save");
  console.log("Claude page signed out: saves on device");

  // 3. No storage (opaque origin): runs, nothing kept
  const n = open("about:blank");
  await sleep(60);
  check(/isn't saving/.test(n.$("#dbBanner").textContent), "no-storage banner");
  await runCardSession(n, "y-1", null, 1);
  check(/Not saved/.test(n.$("#doneSaved").textContent), "no-storage note");
  console.log("no storage: runs, says nothing is kept");

  const errs = [a, b, c, n].flatMap(p => p.errors);
  check(!errs.length, "page errors: " + errs.join("; "));
  console.log("standalone: all checks passed");
  process.exit(0);
})().catch(e => { console.error("FAIL", e.message || e); process.exit(1); });
