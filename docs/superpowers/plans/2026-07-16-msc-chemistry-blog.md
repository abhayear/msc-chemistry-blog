# MSc Chemistry Blog Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Ship a static MSc Chemistry learning-path website matching the Complex Numbers blog UI, with five subject pages filled from the syllabus images.

**Architecture:** Pure static site — shared `css/style.css` + `js/main.js`, home page with filterable subject cards, five subject HTML pages under `subjects/` with sidebar navigation and syllabus content. No build step; serve with `python -m http.server 5500`.

**Tech Stack:** HTML5, CSS3, vanilla JS, Google Fonts (Crimson Pro, Source Sans 3, JetBrains Mono)

## Global Constraints

- Match Complex Numbers blog visual system: dark bg `#0a0e17`, accent `#6366f1`, teal `#2dd4bf`, card bg `#111827`
- Content must cover all five subjects from the approved design spec
- No ads, no PDF export, no backend in v1
- Preserve syllabus wording closely; use HTML `<sub>` for chemical subscripts where helpful
- Project root: `C:\Users\akshay\projects\msc-chemistry-blog`

## File Structure

| File | Responsibility |
|------|----------------|
| `css/style.css` | Site-wide theme, home cards, subject article layout, syllabus unit/hour styles |
| `js/main.js` | Home page subject-card filters only |
| `index.html` | Hero + filterable subject grid |
| `subjects/01-physical-chemistry.html` | Math / Quantum / Thermodynamics syllabus |
| `subjects/02-chy-804-spectroscopy.html` | CHY-804 with hour marks |
| `subjects/03-chy-901-application-spectroscopy.html` | CHY-901 inorganic + organic applications |
| `subjects/04-organic-reaction-mechanisms.html` | Eight mechanism topics |
| `subjects/05-chy-1002-environmental-chemistry.html` | Environmental + books suggested |

---

### Task 1: Shared CSS + JS shell

**Files:**
- Create: `css/style.css`
- Create: `js/main.js`

**Interfaces:**
- Consumes: none
- Produces: CSS classes `.site-header`, `.hero`, `.path-badge`, `.learning-path`, `.path-filters`, `.filter-btn`, `.articles-grid`, `.article-card`, `.card-number`, `.card-body`, `.card-meta`, `.level-tag`, `.article-layout`, `.article-sidebar`, `.sidebar-nav`, `.article-content`, `.syllabus-unit`, `.unit-hours`, `.article-nav`; JS `initFilters()` reading `.filter-btn[data-level]` and `.article-card[data-level]`

- [ ] **Step 1: Create `css/style.css`** with the Complex Numbers token set and layouts (home + article + syllabus extras):

```css
:root {
  --bg-deep: #0a0e17;
  --bg-card: #111827;
  --bg-elevated: #1a2234;
  --text-primary: #e8ecf4;
  --text-muted: #94a3b8;
  --accent: #6366f1;
  --accent-soft: rgba(99, 102, 241, 0.15);
  --teal: #2dd4bf;
  --teal-soft: rgba(45, 212, 191, 0.12);
  --rose: #f472b6;
  --border: rgba(148, 163, 184, 0.12);
  --radius: 12px;
  --font-serif: "Crimson Pro", Georgia, serif;
  --font-sans: "Source Sans 3", system-ui, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, monospace;
  --max-width: 720px;
  --sidebar-width: 280px;
}
```

Include (adapted from the reference blog): base reset, `body::before` radial gradients, sticky header, hero gradient title, filter buttons, article cards, article layout/sidebar, and syllabus helpers:

```css
.syllabus-unit {
  margin: 2rem 0;
  padding-bottom: 1.5rem;
  border-bottom: 1px solid var(--border);
}
.syllabus-unit:last-child { border-bottom: none; }
.unit-header {
  display: flex;
  justify-content: space-between;
  gap: 1rem;
  align-items: baseline;
}
.unit-header h2 {
  font-family: var(--font-serif);
  font-size: 1.35rem;
  margin: 0 0 0.75rem;
}
.unit-hours {
  font-family: var(--font-mono);
  font-size: 0.9rem;
  color: var(--accent);
  flex-shrink: 0;
}
.syllabus-unit h3 {
  font-family: var(--font-serif);
  font-size: 1.05rem;
  margin: 1rem 0 0.35rem;
  color: var(--teal);
}
.article-nav {
  display: flex;
  justify-content: space-between;
  gap: 1rem;
  margin-top: 3rem;
  padding-top: 1.5rem;
  border-top: 1px solid var(--border);
}
.level-physical { background: var(--teal-soft); color: var(--teal); }
.level-spectroscopy { background: var(--accent-soft); color: var(--accent); }
.level-organic { background: rgba(244, 114, 182, 0.12); color: var(--rose); }
.level-environmental { background: rgba(52, 211, 153, 0.12); color: #34d399; }
```

Copy remaining structural CSS from `C:\Users\akshay\projects\es-45-in-v1-spec\complex-numbers-blog\css\style.css` for header, hero, cards, article layout, footer spacing — omit canvas/quiz/science-apps rules.

- [ ] **Step 2: Create `js/main.js`**

```js
document.addEventListener("DOMContentLoaded", () => {
  initFilters();
});

function initFilters() {
  const buttons = document.querySelectorAll(".filter-btn");
  const cards = document.querySelectorAll(".article-card");
  buttons.forEach((btn) => {
    btn.addEventListener("click", () => {
      buttons.forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      const level = btn.dataset.level;
      cards.forEach((card) => {
        card.style.display =
          level === "all" || card.dataset.level === level ? "" : "none";
      });
    });
  });
}
```

- [ ] **Step 3: Verify files exist**

Run (PowerShell):
```powershell
Test-Path css/style.css; Test-Path js/main.js
```
Expected: `True` / `True`

- [ ] **Step 4: Commit**

```powershell
git add css/style.css js/main.js
git commit -m "Add shared CSS theme and filter script."
```

---

### Task 2: Home page

**Files:**
- Create: `index.html`

**Interfaces:**
- Consumes: CSS/JS from Task 1; cards use `data-level` values `physical` | `spectroscopy` | `organic` | `environmental`
- Produces: links to all five `subjects/*.html` files

- [ ] **Step 1: Create `index.html`** with header logo `⚗ MSc Chemistry`, hero badge `5 subjects · MSc syllabus`, title `Master of Science — Chemistry`, and filters: All / Physical / Spectroscopy / Organic / Environmental.

Five cards (exact `href`s and `data-level`):

1. `subjects/01-physical-chemistry.html` — `data-level="physical"` — Physical Chemistry — Math, quantum, thermodynamics
2. `subjects/02-chy-804-spectroscopy.html` — `data-level="spectroscopy"` — CHY-804 Spectroscopy — 60 Hrs
3. `subjects/03-chy-901-application-spectroscopy.html` — `data-level="spectroscopy"` — CHY-901 Application of Spectroscopy — 60 Hrs
4. `subjects/04-organic-reaction-mechanisms.html` — `data-level="organic"` — Organic Reaction Mechanisms — Substitution through elimination
5. `subjects/05-chy-1002-environmental-chemistry.html` — `data-level="environmental"` — CHY-1002 Environmental Chemistry — 60 Hrs

Include Google Fonts link + `css/style.css` + `js/main.js` at end of body.

- [ ] **Step 2: Visual smoke check**

Stop any existing process on 5500, then:
```powershell
python -m http.server 5500
```
Open `http://localhost:5500/` — expect five cards; clicking Spectroscopy filter shows only cards 02 and 03.

- [ ] **Step 3: Commit**

```powershell
git add index.html
git commit -m "Add MSc Chemistry home learning path."
```

---

### Task 3: Physical Chemistry subject page

**Files:**
- Create: `subjects/01-physical-chemistry.html`

**Interfaces:**
- Consumes: shared CSS; sidebar lists all five subjects
- Produces: content sections matching syllabus units 1–3

- [ ] **Step 1: Create page shell** with header, `article-layout`, sidebar (01 current), article header tag `Physical`, title `Physical Chemistry`.

- [ ] **Step 2: Add syllabus body**

Unit **1. Mathematical Concept for Physical Chemistry** (hours badge optional `10` if shown as page mark — prefer omit if ambiguous; do not invent hours):

- A. Basic rules of differentiation, integration and logarithm
- B. Partial differentiation
- C. Exact and inexact differentiation with their applications in thermodynamic properties
- D. Addition and multiplication of Matrix
- E. Permutation and Combination
- F. Probability

Unit **2. Quantum Chemistry** with full paragraphs for A–E from the syllabus image (Schrödinger equation & model systems; variation/perturbation; angular momentum & Pauli; electronic structure / Russell–Saunders / SCF / virial; Hückel MOT).

Unit **3. Thermodynamics** with A Classical, B Statistical, C Non-Equilibrium full paragraphs from the syllabus.

Prev/Next: none / CHY-804.

- [ ] **Step 3: Commit**

```powershell
git add subjects/01-physical-chemistry.html
git commit -m "Add Physical Chemistry syllabus page."
```

---

### Task 4: CHY-804 Spectroscopy page

**Files:**
- Create: `subjects/02-chy-804-spectroscopy.html`

**Interfaces:**
- Consumes: `.unit-hours` for right-aligned hours
- Produces: units 1–5 with hours 4, 12, 12, 20, 12

- [ ] **Step 1: Create page** titled `CHY-804: Spectroscopy`, meta `60 Hrs`.

- [ ] **Step 2: Content**

1. Microwave Spectroscopy — hours **4** — full syllabus paragraph  
2. Vibrational Spectroscopy — hours **12** — A Infrared, B Raman (full text)  
3. Electronic Spectroscopy — hours **12** — A Atomic, B Molecular (full text)  
4. Magnetic Resonance Spectroscopy — hours **20** — A NMR, B NQR (full text)  
5. X-ray diffraction — hours **12** — Bragg, Miller, Laue, Debye–Scherrer, structure factors, phase problem, Ramachandran diagram  

Prev/Next: Physical / CHY-901.

- [ ] **Step 3: Commit**

```powershell
git add subjects/02-chy-804-spectroscopy.html
git commit -m "Add CHY-804 Spectroscopy syllabus page."
```

---

### Task 5: CHY-901 Application of Spectroscopy page

**Files:**
- Create: `subjects/03-chy-901-application-spectroscopy.html`

**Interfaces:**
- Produces: Section 1 Inorganic (A–D hours 5/8/7/6), Section 2 Organic (A–F hours 3/5/3/10/5/8)

- [ ] **Step 1: Create page** titled `CHY-901: Application of Spectroscopy`, meta `60 Hrs`.

- [ ] **Step 2: Content from syllabus**

**1. Inorganic Chemistry**
- A Vibrational spectroscopy (hours on section or A as in image; use **5** on section header if that matches image)
- B ESR — **8**
- C NMR of paramagnetic substances — **7**
- D Mössbauer — **6**

**2. Organic Chemistry**
- A UV-Vis — **3**
- B IR — **5**
- C ORD/CD — **3**
- D NMR — **10**
- E ¹³C NMR / 2D — **5**
- F Mass Spectroscopy — **8**

Use full syllabus wording. Prev/Next: CHY-804 / Organic Mechanisms.

- [ ] **Step 3: Commit**

```powershell
git add subjects/03-chy-901-application-spectroscopy.html
git commit -m "Add CHY-901 Application of Spectroscopy page."
```

---

### Task 6: Organic Reaction Mechanisms page

**Files:**
- Create: `subjects/04-organic-reaction-mechanisms.html`

**Interfaces:**
- Produces: eight numbered mechanism units

- [ ] **Step 1: Create page** titled `Organic Reaction Mechanisms`, tag `Organic`.

- [ ] **Step 2: Eight units with full syllabus text**

1. Aliphatic Nucleophilic substitution (S<sub>N</sub>2, S<sub>N</sub>1, SET, NGP, carbocations, etc.)
2. Aliphatic Electrophilic substitution (S<sub>E</sub>2, S<sub>E</sub>1, S<sub>E</sub>i)
3. Aromatic Electrophilic substitution (arenium ion, Vilsmeier, Gattermann–Koch, etc.)
4. Aromatic Nucleophilic substitution (S<sub>N</sub>Ar, benzyne, S<sub>RN</sub>1, rearrangements)
5. Free radical reactions (Sandmeyer, Hunsdiecker, NBS, etc.)
6. Addition to Carbon–Carbon multiple bonds (hydroboration, Michael, Sharpless, etc.)
7. Addition to Carbon–Hetero multiple bonds (hydrides, Grignard, Wittig, condensations)
8. Elimination Reactions (E2, E1, E1cB, pyrolytic)

Prev/Next: CHY-901 / Environmental.

- [ ] **Step 3: Commit**

```powershell
git add subjects/04-organic-reaction-mechanisms.html
git commit -m "Add Organic Reaction Mechanisms syllabus page."
```

---

### Task 7: Environmental Chemistry + serve verification

**Files:**
- Create: `subjects/05-chy-1002-environmental-chemistry.html`

**Interfaces:**
- Completes the five-subject set; sidebar consistent across all pages

- [ ] **Step 1: Create page** titled `CHY-1002: Environmental Chemistry`, meta `60 Hrs`.

- [ ] **Step 2: Content**

Units 1–6 full text: Environment, Hydrosphere, Soils, Atmosphere, Industrial pollution, Environmental Toxicology.

**Books Suggested**
- i. Environmental Chemistry, S. E. Manahan, Lewis Publishers.
- ii. Environmental Chemistry, Sharma & Kaur, Krishna Publishers.

Prev: Organic Mechanisms; Next: none (or link back to home).

- [ ] **Step 3: Ensure all five subject sidebars list the same five links with `.current` on the active page.**

- [ ] **Step 4: End-to-end verification**

```powershell
# from project root
python -m http.server 5500
```

Then:
```powershell
@(
  "http://localhost:5500/",
  "http://localhost:5500/subjects/01-physical-chemistry.html",
  "http://localhost:5500/subjects/02-chy-804-spectroscopy.html",
  "http://localhost:5500/subjects/03-chy-901-application-spectroscopy.html",
  "http://localhost:5500/subjects/04-organic-reaction-mechanisms.html",
  "http://localhost:5500/subjects/05-chy-1002-environmental-chemistry.html"
) | ForEach-Object { (Invoke-WebRequest $_ -UseBasicParsing).StatusCode }
```
Expected: six lines of `200`.

Manual: filters on home work; each subject page shows syllabus content; mobile width readable.

- [ ] **Step 5: Commit**

```powershell
git add subjects/05-chy-1002-environmental-chemistry.html
git commit -m "Add Environmental Chemistry page and finish syllabus site."
```

---

## Spec coverage checklist

| Spec requirement | Task |
|------------------|------|
| Dark Complex Numbers UI | Task 1 |
| Home hero + filterable cards | Task 2 |
| Physical Chemistry | Task 3 |
| CHY-804 + hours | Task 4 |
| CHY-901 + hours | Task 5 |
| Organic mechanisms | Task 6 |
| Environmental + books | Task 7 |
| Serve on localhost:5500 | Task 7 |
| No ads / no PDF / no backend | All tasks (omitted) |
