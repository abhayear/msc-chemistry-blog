# MSc Chemistry Blog — Design Spec

**Date:** 2026-07-15  
**Status:** Approved in chat (Approach 1)  
**Project path:** `C:\Users\akshay\projects\msc-chemistry-blog`

## Goal

Build a static educational website in the same style as the Complex Numbers learning-path blog (`localhost:5500`): dark theme, hero, filterable subject cards, and subject detail pages. Content comes from the user’s MSc Chemistry syllabus images.

## Non-goals (v1)

- Advertisement banners from screenshots
- Full textbook-length essays / 2000-page book
- PDF export (can add later like the math blogs)
- Backend, login, or CMS

## Reference UI

Clone patterns from `es-45-in-v1-spec/complex-numbers-blog`:

- Sticky header with logo + nav
- Hero with badge + title + short intro
- Card grid with filters
- Subject/article pages with readable serif/sans typography
- Dark background (`#0a0e17`), teal/indigo accents, Crimson Pro + Source Sans 3

## Information architecture

### Home (`index.html`)

- Brand: **MSc Chemistry**
- Nav: Subjects (home), Start Reading (first subject)
- Filters: All | Physical | Spectroscopy | Organic | Environmental
- Five subject cards:

| # | Subject | Source |
|---|---------|--------|
| 01 | Physical Chemistry | Math concepts, Quantum Chemistry, Thermodynamics |
| 02 | CHY-804 Spectroscopy | Microwave, Vibrational, Electronic, Magnetic Resonance, X-ray |
| 03 | CHY-901 Application of Spectroscopy | Inorganic + Organic spectroscopy applications |
| 04 | Organic Reaction Mechanisms | 8 mechanism topics (substitution through elimination) |
| 05 | CHY-1002 Environmental Chemistry | Environment through Toxicology + books |

### Subject pages (`subjects/*.html`)

Each page:

- Same site chrome (header)
- Title, hours if known (60 Hrs where syllabus states it)
- Numbered units with bold titles
- Lettered subsections with syllabus body text
- Right-aligned hour marks where present in syllabus (804/901)
- Prev/Next links between subjects

## Content fidelity

- Preserve syllabus wording closely (fix typos only when clearly OCR/noise)
- Keep chemical notation readable in HTML (subscripts via Unicode or `<sub>` where helpful)
- Include “Books Suggested” on Environmental Chemistry

## Technical stack

- Static HTML + CSS + small JS for filters
- No build step
- Serve with `python -m http.server 5500`

## File layout

```
msc-chemistry-blog/
  index.html
  css/style.css
  js/main.js
  subjects/
    01-physical-chemistry.html
    02-chy-804-spectroscopy.html
    03-chy-901-application-spectroscopy.html
    04-organic-reaction-mechanisms.html
    05-chy-1002-environmental-chemistry.html
  docs/superpowers/specs/
```

## Success criteria

1. Home page visually and structurally similar to Complex Numbers blog
2. All five subjects from the images are reachable and readable
3. Filters hide/show the correct cards
4. Site works on desktop and mobile
5. Opens at `http://localhost:5500/` when served from project root
