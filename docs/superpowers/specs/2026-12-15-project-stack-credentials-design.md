# Project Stack and Credentials Experience

## Goal

Make the portfolio feel like a complete professional profile: projects should unfold as a cinematic stacked sequence while a new résumé-backed credentials section presents verified experience and certifications.

## Project scroll experience

- On desktop and tablet, visible project cards become a sticky stack. Each incoming card rises over the previous card while the previous card scales down, dims, and softens slightly.
- The project toolbar shows the active project number, total, title, and a progress rail.
- Project filters remain functional. Filtering rebuilds the visible stack and its progress state.
- On mobile, cards use a lighter sequential pop reveal instead of sticky positioning.
- With reduced motion enabled, projects use a static layout with no stacked transforms.
- Existing pointer tilt and spotlight interaction stay available on fine pointers without fighting the scroll transforms.

## Credentials and experience

- Add a dedicated Credentials section between Projects and Journey.
- Feature the RENUMED Pharmaceutical Lab Software Developer Internship (Sep–Nov 2026) as the primary card.
- Present only résumé-verified facts: the deployed Python/Django/MySQL/JavaScript ERP, 47-model MySQL schema, and batch-level inventory ledger.
- Add four certification cards: Generative AI and Large Language Models — NPTEL; Agentic AI — Oracle; .NET Development — KantaScript; AR/VR — IOFT.
- Do not invent dates, credential IDs, or certificate links absent from the résumé.
- Include an animated 47-model metric, staggered card reveals, a latest-résumé action, a primary navigation link, and a Command Center command.

## Visual language

Use the current dark, cyan, violet, glass-and-grid system. The internship card should feel denser and more important than the certification cards. Motion should be polished and purposeful, with depth coming from scale, opacity, blur, glow, and z-order instead of excessive rotation.

## Accessibility and resilience

- Keep meaningful content in semantic HTML and navigation anchors.
- Status text updates use polite live regions.
- Animation is progressive enhancement: the content is readable when JavaScript is unavailable.
- Honor `prefers-reduced-motion` and avoid sticky choreography below 901px.
- Preserve keyboard navigation, project filter state, and readable contrast.
