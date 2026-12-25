# JazzHQ — AI Agent Decision Playbook

**All That Jazz · Episode 03**. An interactive resource for visitors arriving from Instagram after commenting `AGENT`. The practical theme: **Stop building AI agents for everything. You might not even need one.**

## Start and build

Requires Node.js 24.x. Use the actual Next.js project, not the review-only preview, for deployment:

```sh
npm ci
npm run dev
npm run typecheck
npm run test:logic
npm run build
```

Static export appears in `out/`. On Vercel, connect the repository using the Other (static-site) preset, with `npm run build` and `out` as the output directory. There are no environment variables, server functions, external AI calls or databases.

During review, `src/app/layout.tsx` sets `robots.index=false` and `robots.follow=false`, and `public/robots.txt` disallows indexing. The Vercel configuration also sends an X-Robots-Tag noindex header. Review and explicitly remove these restrictions only when the resource is approved for public launch.

## Architecture

| File | Purpose |
| --- | --- |
| `src/app/page.tsx` | Editorial layout and all nine content sections |
| `src/app/globals.css` | JazzHQ cream-grid editorial visual system and responsive styles |
| `src/data/content.ts` | Editable educational content, examples, FAQs, source links and URLs |
| `src/components/Header.tsx` | Accessible mobile navigation, persistent non-overlapping JazzClub CTA |
| `src/components/DecisionTool.tsx` | Interactive six-question assessment using React `useState` only |
| `src/lib/decision.ts` | Pure deterministic and conservative recommendation function |
| `src/components/DecisionTree.tsx` | Accessible SVG with mobile-specific visual reflow |
| `tests/decision.test.mjs` | 14 tests, including all 729 possible question combinations |
| `public/assets/jazzhq.svg` | Original JazzHQ brand mark copied from design reference |
| `public/downloads/JazzHQ-AI-Agent-Decision-Playbook.pdf` | Real four-page printable PDF |
| `OFFICIAL_SOURCES.md` | Primary research, verified claims and educational distinctions |
| `VALIDATION.md` | Verification and remaining production gates |

The preview at `public/preview.html` is an offline review artifact built by `node make_preview.cjs` from the TSX page, shared CSS and decision rules. Its JavaScript re-renders the same deterministic logic for offline browser interaction. It is **not** the Next.js production build.

## Decision logic

All six answers are memory-only; there is **no** localStorage, sessionStorage, cookie, analytics, forms, AI requests or server processing. Changes update the result immediately.

1. If a single response suffices and no external tool or investigation is needed, recommend a **simple prompt**.
2. Otherwise, if the process is not established as unknown+dynamic+multistep+tool-driven, recommend a **predefined workflow** as the conservative starting point.
3. When the steps are unknown, the task is multi-step, dynamic investigation is required, and external tools are needed, **consider an agent** with safeguards.
4. Independently add caution for material error impact, human approval, uncertainty, tool access and operational recovery.

This is a *JazzHQ educational interpretation*, not a formal risk or architecture assessment. Every recommendation includes reasoning, a concrete first build and operational risks.

## Content maintenance

Edit titles, business scenarios, comparison copy, FAQ and references in `src/data/content.ts`. Adjust questions or branching in `src/lib/decision.ts`; update tests and the printable PDF together to prevent conceptual drift. Rebuild PDF with `python create_playbook.py` (ReportLab) when the framework changes. Keep `playbookUrl` pointed at an existing file under `public/downloads/`.

Change JazzClub signup only via `registrationUrl`, which opens in a new tab with `noopener noreferrer`. Copy is intentionally accurate: **"Register your interest in JazzClub and stay connected with future community updates."** The resource does not embed the form or collect visitor information. No tracking scripts or third-party scripts are present. The visual system references Inter if installed, with a native system sans-serif fallback; no externally fetched fonts.

## Mobile and accessibility

Built at 320–1440px with a compact hero, large touch targets, semantic `fieldset` and `legend` radio controls, `aria-live` result, keyboard focus states, link labels and responsive SVG diagram. The sticky header is the sole persistent CTA; no bottom overlay. `prefers-reduced-motion` disables transitions.

## Future resource hub migration

To mount under a JazzHQ resources route, update absolute asset and download paths or supply a Next.js `basePath`. Preserve the standalone decision module and content data, then set canonical metadata and social previews only when the final public URL exists. Consider versioning assessment questions and PDF contents together. Avoid collecting or transmitting answers without a new privacy review.

## Repository safety

- Primary read-only reference: https://github.com/Sasisampath/Buyer-Guidehttp.github.io
- Secondary read-only reference: https://github.com/sksasikumar0712-cell/JAZZHQ-UPDATE-Chennai
- Approved destination **for a later push**, not yet published: https://github.com/Sasisampath/AI-Agent-Decision-Playbook

**No repositories were modified in this preparation step.**


## Vercel deployment settings

Import this repository at the root after launch approval. Select Other (static-site), Node.js 24.x, `npm ci` for install, `npm run build` for build, and `out` for output. The checked-in `vercel.json`, `package-lock.json` and `.nvmrc` record these settings. No environment variables are needed. To inspect the production export locally, serve `out/` with a static server; do not use `next start`. Keep the HTML robots metadata, `robots.txt`, and Vercel `X-Robots-Tag` header until public indexing is approved.

The PostCSS override pins a patched transitive build dependency; review it when upgrading Next.js and re-run the package audit and production build.
