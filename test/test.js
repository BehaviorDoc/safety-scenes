const { JSDOM } = require("jsdom");
const fs = require("fs");
const dir = process.argv[2];
const html = fs.readFileSync(dir + "/index.html", "utf8");
const scenes = JSON.parse(fs.readFileSync(dir + "/scenes.json", "utf8"));
const sleep = ms => new Promise(r => setTimeout(r, ms));
const store = {}; const listeners = [];
function snap(){ const docs = Object.entries(store).map(([id, d]) => ({ id, data: () => JSON.parse(JSON.stringify(d)) })); return { docs }; }
const db = { collection(p){ const q = { orderBy(){ return q; }, limit(){ return q; },
  onSnapshot(next){ listeners.push(next); setTimeout(() => next(snap()), 5); return () => {}; },
  doc(id){ return { set: async d => { store[id] = d; listeners.forEach(l => l(snap())); } }; } }; return q; } };
const dom = new JSDOM(html, { runScripts: "dangerously", pretendToBeVisual: true, beforeParse(w){
  w.fetch = async () => ({ json: async () => scenes });
  w.claude = { use: async n => n === "db" ? db : n === "user" ? { me: async () => ({ id: "u1", name: "Test RBT" }) } : null };
  w.HTMLDialogElement.prototype.showModal = function(){ this.open = true; };
  w.HTMLDialogElement.prototype.close = function(){ this.open = false; };
  w.SVGElement.prototype.getBoundingClientRect = () => ({ left: 0, top: 0, width: 1200, height: 800 });
}});
const w = dom.window, d = w.document, $ = s => d.querySelector(s), $$ = s => [...d.querySelectorAll(s)];
const errors = []; w.addEventListener("error", e => errors.push(e.message));
(async () => {
  await sleep(50);
  console.log("deck thumbs", $$("#deck .thumb").length, "| info:", $("#deckInfo").textContent);
  // learner mode, 5 scenes
  $('#optCount button[data-v="5"]').click();
  $("#learner").value = "test-001"; $("#startBtn").click();
  for (let t = 0; t < 5; t++){
    const id = w.eval("L.scene.id"); const sc = scenes.scenes.find(s => s.id === id);
    // miss first on trial 0, then hit
    const tap = (x, y) => $("#lvStage").dispatchEvent(new w.MouseEvent("click", { clientX: x, clientY: y, bubbles: true }));
    if (t === 0){ tap(5, 5); }
    tap(sc.hazard.cx, sc.hazard.cy); await sleep(1000);
    if (w.eval("L.phase") !== "size") throw new Error("not size phase: " + w.eval("L.phase"));
    if (t === 1) $("#promptBtn").click();
    const sizeBtns = $$("#lvAnswers .sizebtn"); sizeBtns.find(b => b.dataset.ok).click(); await sleep(1000);
    const ch = $$("#lvAnswers .choice"); if (t === 2) ch.find(b => !b.dataset.ok).click();
    ch.find(b => b.dataset.ok).click(); await sleep(1000);
    if (w.eval("L.phase") !== "done") throw new Error("not done");
    if ($("#nextBtn").classList.contains("hidden")) throw new Error("no next");
    $("#nextBtn").click(); await sleep(20);
  }
  console.log("done view shown:", !$("#doneView").classList.contains("hidden"), "|", $("#doneSummary").textContent);
  const rec = Object.values(store)[0];
  console.log("saved sessions", Object.keys(store).length, "trials", rec.trials.length, "rbt", rec.rbtName, "learner", rec.learner);
  console.log("trial0", JSON.stringify(rec.trials[0]), "\ntrial1", JSON.stringify(rec.trials[1]), "\ntrial2", JSON.stringify(rec.trials[2]));
  // card mode
  $("#againBtn").click();
  $('.modecard[data-mode="card"]').click(); $("#optRole").click(); $("#startBtn").click();
  for (let t = 0; t < 3; t++){
    const rows = $$("#cvScores .scorerow");
    rows[0].querySelector('[data-v="+"]').click();
    $$("#cvScores .scorerow")[1].querySelector('[data-v="P"]').click();
    $$("#cvScores .scorerow")[1].querySelectorAll(".ptype button")[1].click();
    $$("#cvScores .scorerow")[2].querySelector('[data-v="-"]').click();
    $("#flipBtn").click(); const steps = $$("#cvBack .step").length; $("#flipBtn").click();
    if (t === 0) console.log("card rows", rows.length, "back steps", steps, "hint:", $("#cvScores .hint").textContent);
    [...$$("#cvScores .btn.primary")].pop().click(); await sleep(20);
  }
  $$("[data-end]")[1].click(); await sleep(50);
  console.log("sessions", Object.keys(store).length, "card trial", JSON.stringify(Object.values(store)[1].trials[0]));
  // data tab
  d.querySelector('.tabs button[data-tab="data"]').click(); await sleep(20);
  console.log("data learner options", $$("#dataLearner option").map(o => o.value).join(","));
  console.log("mastery:", $$(".mcard").map(m => m.textContent.replace(/\s+/g, " ")).join(" | "));
  console.log("session rows", $$("#dataBody table")[0].querySelectorAll("tbody tr").length, "scene rows", $$("#dataBody table")[1].querySelectorAll("tbody tr").length);
  // cards viewer
  d.querySelector('.tabs button[data-tab="cards"]').click();
  $$("#deck .thumb")[8].click(); $("#vFlip").click();
  console.log("viewer open", $("#viewer").open, $("#vTitle").textContent, "back steps", $$("#vBack .step").length);
  $('#cfSize button[data-v="uhoh"]').click(); console.log("uhoh filter", $$("#deck .thumb").length);
  // 2 sizes, no 911
  d.querySelector('.tabs button[data-tab="run"]').click();
  $('.modecard[data-mode="learner"]').click(); $('#optSizes button[data-v="2"]').click(); $("#opt911").click();
  $('#optCount button[data-v="0"]').click(); console.log("2-size deck:", $("#deckInfo").textContent);
  console.log("errors", errors);
  process.exit(0);
})().catch(e => { console.error("FAIL", e, errors); process.exit(1); });
