# Safety Scenes

Safety Scenes is a digital tool for ACT ABA. It teaches a learner to:

1. spot a problem in a picture,
2. say how big it is (little deal, uh-oh or big deal), and
3. pick what to do (stop, don't touch, tell a grown-up, get away, get help).

It runs on an iPad or any browser. You don't need to print or laminate anything.

It runs in two places from the same code:

- **As a plain website** (`index.html`), for anyone. There's no account and no sign-in. Sessions save on the device, the site works offline after the first visit, and it can be added to the home screen like an app.
- **As a Claude page** (`page.html`), owned by Josh. Signed-in staff save to one shared record that everyone with access can see.

This repository holds both, plus the code that draws the scenes, so the scenes can be changed and rebuilt.

![Scene previews](thumb.png)

## The scenes

There are 36 scenes: 12 at home, 12 at school and 12 in the community. Each place has 4 little deals, 4 uh-ohs and 4 big deals. Every scene has three parts:

- **A tap zone:** the circle around the problem that counts as a correct tap.
- **A right first step**, plus any other answers that also count.
- **A back card:** 2 or 3 steps with pictures, like *Stop → Look → Tell a grown-up*.

| Place | Little deal | Uh-oh | Big deal |
|---|---|---|---|
| Home | Spilled juice, Toy on a high shelf, Broken toy, Can't open my snack | Knife on the counter, Medicine or cleaner left out, Someone knocks at the door, Smoke alarm chirping | Fire in the house, Smoke from the kitchen, Stove on with no grown-up, Grown-up fell and won't get up |
| School | Broken pencil, Can't find my lunchbox, Can't open my container, Wet sleeve at the sink | Door open to the parking lot, Friend climbing on the table, Spill on the floor, Scissors on the floor | Fire drill, Fire alarm and smoke, Friend hurt on the playground, Lockdown drill |
| Community | Dropped ice cream, Shoe untied, Can't reach the water fountain, Kite stuck in a tree | Dog off its leash, Broken glass, Slide is too hot, Stranger offers candy | Ball in the road, Lost in the store, Car backing up, Stranger wants me in a car |

Contact sheets of every scene are in [`docs/scene-previews`](docs/scene-previews). The magenta circle on each picture is its tap zone.

## Two ways to run it

You pick the mode on the **Run** tab before the session starts.

### Learner taps (automated)

The learner works the iPad. Each scene has three steps:

1. **"Find the problem."** The learner taps the picture. A tap inside the zone is correct. A miss makes the zone pulse yellow so the learner can see where it is.
2. **"How big is it?"** The learner taps Little deal, Uh-oh or Big deal.
3. **"What do you do?"** The learner taps one of 2 or 3 picture choices. A wrong pick fades, and the right one pulses as a model.

The tool scores each step from the learner's **first** answer:

- **+** if the first answer was right with no prompt.
- **P** if the first answer was right and the RBT had tapped **Prompted this step** first. The RBT can also pick the prompt type: gestural, verbal, model, partial physical or full physical.
- **–** if the first answer was wrong, prompted or not.

The RBT can also **Skip step**. When the role play option is on, the RBT scores it with +, P or – after the learner acts out the back card.

### Card mode (like paper)

The RBT drives everything, the same way as with paper cards:

- The RBT shows the scene and asks the question for each step. Each row shows the words to say.
- **Show the problem** circles the hazard. **Flip card** shows the steps on the back.
- The RBT taps **+**, **P** or **–** for each skill: Spot, Size, What to do, and Role play when that option is on. Tapping **P** shows the prompt type choices.
- A step left blank isn't scored. **Skip card** moves on without saving that card.

### Setup options

- **Places:** home, school and community. Any mix works.
- **Sizes:** 3 sizes (little / uh-oh / big), or 2 sizes (little / big). Uh-oh scenes are left out in 2-size mode.
- **Scenes per session:** 5, 10, 15 or all.
- **Teach Call 911:** when this is off, scenes that need 911 use *Tell a grown-up* instead, and *Call 911* is never shown as a choice.
- **Include lockdown drill:** off by default, so the lockdown scene is left out unless the team turns it on.
- **Add role play step**
- **Answer choices** (learner mode only): 2 or 3.

## How data is saved

Where a session is saved depends on how the tool was opened. A banner at the top of the page says which case applies.

| Opened as | Saved where | Who sees it |
|---|---|---|
| Claude page, signed in with Contributor access | Claude's shared database, in the `sessions` collection | Everyone with access to the page |
| The website, or the Claude page signed out | This device's browser storage | Anyone using that device and browser |
| A browser that blocks storage (some private modes) | Nowhere. The session still runs. | No one |

In every case, the tool asks for a **learner code, not a name**.

### Device saving (the website)

**How sessions are kept:**
- Each session is written to the browser's local storage after every scored scene, so a session that ends early is not lost.
- The page asks the browser to keep that storage, so it isn't cleared when space runs low.
- A **Your name** field appears in setup, so the data shows which RBT ran the session. The tool remembers the name on that device.

**The Data tab** shows the same mastery, sessions and by-scene tables as the Claude page, using that device's sessions. It also has three buttons:
- **Export data (CSV)** saves one row per scored scene. The columns are session, date, learner, mode, RBT, scene, place, size, and each skill's score with its prompt type. The file opens in Excel or Google Sheets.
- **Save backup** saves every session on the device as one `.json` file.
- **Load backup** merges a backup file into this device. A session already on the device is replaced only if the backup's copy is newer. This is how you move data to a new iPad, or put several iPads' data together on one.

**On iPads:** add the site to the home screen with Share, then Add to Home Screen, and open it from there. Safari can clear storage for a website that hasn't been visited in a while. A home-screen app keeps its data, and it works with no internet. Export or back up regularly anyway, because data on one iPad isn't copied anywhere else.

### Shared saving (the Claude page)

**Where it saves:** the page uses the Claude artifact runtime. `claude.use("db")` gives it the shared database, and `claude.use("user")` gives it the signed-in RBT's name.

**What's saved:**
- Each session is one document in the `sessions` collection, written after every scored scene.
- A session record holds `learner`, `mode`, `startedAt`, `updatedAt`, `rbtId`, `rbtName`, `settings` and `trials`.
- Each trial is `{scene, size, spot, size_, do, role}`. Each skill is `{s: "+" | "P" | "-", p: promptType | null}`, or `null` if it wasn't scored. Device saving uses the same shape.

**The Data tab** reads the latest 500 sessions. **Export data (CSV)** asks before saving the file.

**Access:**
- Staff need **Contributor** access to save.
- A signed-in Viewer can run sessions, but they don't save. The done screen says so.
- Opening the page signed out (for example from an "anyone with the link" share) falls back to saving on the device.

### Mastery

Mastery is 80% or more independent, on 5 sessions in a row, with at least 2 scenes scored in each session. Percent means independent (+) out of all scored attempts, so P counts as not independent.

## Hosting the website

`index.html` is a complete page, built from `page.html` by `src/make_site.py`. It adds a real document head, the home-screen tags and the web app manifest. `sw.js` caches the app the first time it opens, so it works with no internet.

**GitHub Pages:** in the repo, open Settings, then Pages, and deploy from the `main` branch, root folder. The site is public, but it holds no client data; sessions only ever live on each device. On a free GitHub plan, the repository has to be public for Pages to work.

**Any other static host,** or locally:

```
python3 -m http.server 8000
```

Then open http://localhost:8000. Opening `index.html` straight from disk won't work, because the page loads `scenes.json` with `fetch`. Offline support needs https (or localhost).

## Changing the tool or the scenes

**Editing the page:** edit `page.html`, then run `python3 src/make_site.py` to rebuild `index.html`. Republish `page.html` to the same Claude page link to keep its saved data and URL. When files are added to the site, bump `VERSION` in `sw.js`.

**Editing the scenes:** all the art is drawn in code as SVG, so a scene is changed by editing Python and rebuilding.

| File | What it holds |
|---|---|
| `src/lib.py` | Shared drawing parts: people, arm poses, faces, trees, houses, alarms, colors. |
| `src/scenes.py` | One function per scene. Each returns the SVG body and the tap zone `(cx, cy, r)` on a 1200×800 canvas. The learner is always the child in the teal shirt. |
| `src/build.py` | The step icons, each scene's answer, extra accepted answers, back-card steps and no-911 answer (`META`), and the choice labels. It writes `scenes.json`. |
| `src/make_site.py` | Builds `index.html` from `page.html`. |
| `src/make_icons.py` | Draws the home-screen icons in `icons/`. |

To rebuild the scenes and the site:

```
pip install cairosvg pillow
python3 src/build.py scenes.json
python3 src/make_site.py
```

To preview the art, run the command below. It writes one PNG per scene and a contact sheet per place, with the tap zone drawn in magenta:

```
python3 src/scenes.py previews all          # or: home | school | community
```

## Tests

The tests use [jsdom](https://github.com/jsdom/jsdom):

```
cd test
npm install
npm test
```

- **`test.js`** runs on a fake shared database, like the Claude page signed in:
  - a learner-mode session, with a miss, a prompt and a wrong choice;
  - a card-mode session, with prompt types.

  It checks what was saved, then checks the Data tab, the card viewer, the filters and the 2-size deck.
- **`standalone.js`** covers the cases without shared data:
  - a plain web host, where it checks device saving, the RBT name, the Data tab, the CSV export and a backup merged from a second device;
  - the Claude page signed out, which falls back to the device;
  - a browser with no storage, where the session still runs and the page says nothing is kept.

## Files

```
index.html             the website (built from page.html)
page.html              the Claude page
scenes.json            built scene data: 36 scenes, SVG art, tap zones, answers, steps, icons
sw.js                  offline cache for the website
manifest.webmanifest   home-screen app details
icons/                 home-screen icons
thumb.png              preview image
src/                   scene, icon and site build code
docs/scene-previews/   contact sheets of all scenes
test/                  jsdom tests
```
