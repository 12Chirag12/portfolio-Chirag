# Project Stack and Credentials Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a cinematic, filter-aware project stack and a complete résumé-backed credentials section.

**Architecture:** Keep the existing single-page Flask structure. Semantic content and UI hooks live in the template, presentation and responsive fallbacks live in the stylesheet, and small progressive-enhancement controllers manage project stack state and metric animation in the existing JavaScript entry point.

**Tech Stack:** Flask/Jinja, semantic HTML, CSS custom properties and sticky positioning, vanilla JavaScript, Python unittest.

**Spec:** `docs/superpowers/specs/2026-12-15-project-stack-credentials-design.md`

## Global Constraints

- Use only facts verified in `C:/Users/chira/Downloads/Chirag_Patil_CV.pdf`.
- Do not add certificate dates, credential IDs, or external certificate URLs not present in the résumé.
- Stacked motion is desktop/tablet-only at widths of 901px and above.
- Mobile uses sequential reveal; reduced-motion mode uses a static readable layout.
- Project filters, pointer tilt, navigation, and Command Center behavior must continue to work.

## Review Focus

- A filtered project subset must update active index, title, total, and progress without hidden cards affecting the stack.
- Resizing across 900/901px must cleanly enable or disable sticky state and inline transforms.
- Reduced-motion users must see all projects and metrics without scrolling animation dependencies.
- The latest résumé link must resolve to the bundled PDF, not the superseded filename.
- The seven-item navigation must remain usable at compact desktop widths and in the mobile menu.

---

### Task 1: Content contract and regression coverage

**Files:**
- Modify: `tests/test_app.py`
- Modify: `portfolio/templates/index.html`
- Create: `portfolio/static/documents/Chirag_Patil_CV.pdf`

**Interfaces:**
- Produces: `#credentials`, four `[data-credential-card]` articles, `[data-project-stack]`, stack status elements, and the latest résumé URL.

- [ ] **Step 1: Write a failing page-content test** asserting the credentials landmark, verified RENUMED copy, four certification cards, project-stack hook, and latest résumé URL.
- [ ] **Step 2: Run `python -m unittest tests.test_app -v`** and confirm the new assertions fail.
- [ ] **Step 3: Add semantic stack status markup, the Credentials section, updated section numbering, navigation link, and latest résumé links to `portfolio/templates/index.html`; copy the supplied PDF to the static documents folder.**
- [ ] **Step 4: Run `python -m unittest tests.test_app -v`** and confirm all content tests pass.

### Task 2: Responsive project stack controller

**Files:**
- Modify: `portfolio/static/js/script.js`
- Modify: `portfolio/static/css/styles.css`
- Test: `tests/test_app.py`

**Interfaces:**
- Consumes: `[data-project-stack]`, `[data-project-card]`, project filter buttons, and stack status elements.
- Produces: `initProjectStack()`, `projects:filterchange`, `.is-stack-ready`, `.is-stack-active`, and per-card stack CSS properties.

- [ ] **Step 1: Extend the regression test** to assert the stack controller and reduced-motion/static styling hooks are shipped.
- [ ] **Step 2: Run the focused test** and confirm failure before implementation.
- [ ] **Step 3: Implement `initProjectStack()`** with requestAnimationFrame scroll updates, visible-card indexing, filter refresh, resize/motion cleanup, and status/progress updates.
- [ ] **Step 4: Add desktop sticky-stack CSS** with depth, incoming-card pop, internal visual parallax, and non-conflicting individual `scale`/`translate` properties.
- [ ] **Step 5: Add mobile and reduced-motion fallbacks** that remove sticky state and keep a simple sequential reveal.
- [ ] **Step 6: Run unit tests and `node --check portfolio/static/js/script.js`** and confirm both pass.

### Task 3: Credentials motion and integration

**Files:**
- Modify: `portfolio/static/js/script.js`
- Modify: `portfolio/static/css/styles.css`
- Modify: `portfolio/templates/index.html`
- Test: `tests/test_app.py`

**Interfaces:**
- Consumes: `[data-count-to]`, `#credentials`, Command Center command list.
- Produces: `initCredentialCounters()` and an animated `47` schema-model metric.

- [ ] **Step 1: Add assertions** for the credentials command, counter hook, and four verified issuer/title pairs.
- [ ] **Step 2: Run the focused test** and confirm the assertions fail.
- [ ] **Step 3: Implement the credentials card layout and responsive styling** using the existing visual language and staggered reveal delays.
- [ ] **Step 4: Implement `initCredentialCounters()`** with IntersectionObserver, requestAnimationFrame, and immediate final values for reduced motion or unsupported observers.
- [ ] **Step 5: Add Credentials to the Command Center and update résumé download matching.**
- [ ] **Step 6: Run unit tests and JavaScript syntax validation** and confirm both pass.

### Task 4: Integrated interaction verification

**Files:**
- Verify: `portfolio/templates/index.html`
- Verify: `portfolio/static/css/styles.css`
- Verify: `portfolio/static/js/script.js`

**Interfaces:**
- Consumes: the completed page at `http://127.0.0.1:8000/`.
- Produces: evidence that desktop, filters, mobile, reduced motion, navigation, and the résumé action work together.

- [ ] **Step 1: Run the complete Python test suite and JavaScript syntax check.**
- [ ] **Step 2: Start or restart the local Flask server.**
- [ ] **Step 3: Verify desktop stacking** by scrolling through all six cards and checking active status/progress.
- [ ] **Step 4: Verify each project filter** rebuilds the visible stack and correct count.
- [ ] **Step 5: Verify Credentials content, animated metric, nav link, Command Center command, and résumé link.**
- [ ] **Step 6: Verify mobile and reduced-motion fallbacks** and confirm no overlapping or hidden content.
