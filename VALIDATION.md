# Vercel deployment correction — 25 December 2026

Vercel successfully compiled, type-checked and exported commit `2ff473c`, but failed during packaging (`NEXT_NO_ROUTES_MANIFEST`) because the Next.js preset looked for an internal routing manifest in the static `out` directory. The corrected `vercel.json` uses `framework: null` (Other/static-site preset), while preserving the build command, output directory, dependencies, security and review-indexing headers. A new Vercel deployment will validate the packaging.

---

# Production build validation — 25 December 2026

**Status: PASS (local production export). No deployment initiated.**

This supersedes the environment-limited build statements in the historical review below.

## Reproducible build
- Node.js 24.24.0, npm 11.21.3, Next.js 15.5.31, PostCSS 8.5.35.
- A clean `npm ci` from the checked-in lockfile succeeded; `npm run typecheck` passed; `NEXT_TELEMETRY_DISABLED=1 npm run build` exited 0.
- Next.js compiled without build/compiler warnings and generated the static homepage and 404 into `out/`. First Load JS reported by Next: 106 kB.
- `npm audit --omit=dev` reported 0 known vulnerabilities at verification time. The patched PostCSS override addresses the prior transitive audit findings.
- Vercel settings: Other (static-site) preset, Node 24.x, `npm ci`, `npm run build`, output `out`. No environment variables required.

## Actual compiled-export browser smoke test
- Served the real `out/` directory by local HTTP (no preview HTML substituted) and exercised it using headless Chromium.
- 320, 390, 768 and 1440px: no horizontal page overflow; headings, local logos and internal anchor targets present.
- Download links returned the exact static PDF/ZIP bytes and browser download completed; external JazzClub registration links use a new tab and noopener.
- Prompt, workflow and agent recommendation paths, high-impact warning, reset and mobile navigation. All 14 deterministic unit tests pass, including all 729 combinations.
- No JS page errors, HTTP errors, third-party network requests, cookies or local/session storage entries during the test.
- HTML meta robots remains noindex/nofollow; disallow-all robots.txt and Vercel X-Robots-Tag configuration retained.

## Remaining pre-publication checks
- Vercel-hosted build itself has not been run; no project was deployed. Import the verified revision only after launch approval.
- Device-specific Instagram in-app, iOS Safari, Android and full screen-reader testing have not been performed. Validate the external registration form independently without submitting personal information.
- Keep the indexing restrictions during review. Existing screenshots belong to the original review previews, not the production-export browser smoke test.

---

# Historical review record (before production verification)

# Validation — All That Jazz Episode 03

Date: 2026-12-25

## Verified

- ✅ GitHub inspection of two JazzHQ design references and target repository metadata (target exists but has no files).
- ✅ Brand SVG from the reference bundle used locally; JazzHQ color tokens and editorial patterns match requirements.
- ✅ Six-question deterministic logic in `src/lib/decision.ts`.
- ✅ `node --experimental-strip-types --test tests/decision.test.mjs`: 14 passing tests, including all **729** answer combinations, default result, workflow trigger, agent trigger, high-impact and approval warnings, uncertain cases and reset expectations.
- ✅ Chrome/Playwright **standalone markup** preview interaction: default=prompt; tools=yes=workflow; unknown multistep dynamic tools=agent; high-impact warning; reset=prompt; mobile navigation opens and closes.
- ✅ Browser preview at 1440, 390 and 320 px: scrollWidth=viewport width (no horizontal overflow), logo loaded, zero page-level JS exceptions.
- ✅ Header JazzClub link opens externally. No local data collection, cookies, analytics, tracker, AI API, backend or authentication in source.
- ✅ Four-page PDF generated at `public/downloads/JazzHQ-AI-Agent-Decision-Playbook.pdf`; rendered and visually reviewed. Includes comparison matrix, vector decision chart, six questions, five business examples, hidden costs, checklist and reference links.
- ✅ Original SVG is local, SVG tree has title and description, mobile alternative retains screen-reader access to the descriptive SVG.
- ✅ Noindex in metadata and robots.txt during review.

## Validation limitations and pending gates

- ⚠️ `npm install --offline` failed (`ENOTCACHED` for @types/node), as package archives are unavailable. Consequently **`next build` and complete TypeScript type-checking have not been run**. A passing static JSX syntax check or standalone preview is not a substitute.
- ⚠️ The browser screenshots are from standalone HTML rendered from the TSX markup, shared CSS and an offline version of the same decision rule. They are not screenshots of a deployed or compiled Next.js app.
- ⚠️ Before public deployment: run `npm ci` or `npm install`, `npm run typecheck`, `npm run test:logic`, `npm run build`, then perform link, download, keyboard and iOS/Android in-app browser smoke checks against the built artifact.
- ⚠️ Keep `noindex` until launch is approved. For a public release, set indexing deliberately and add canonical URL/social preview metadata.

## Privacy checks

Survey answers exist only in React `useState`; there are no fetch calls. The registration CTA is a normal external `target="_blank"` link with `rel="noopener noreferrer"`. Privacy review required before adding analytics or sign-in later.

## Visual deliverables

- `screenshots/JazzHQ-Agent-desktop-hero.png`
- `screenshots/JazzHQ-Agent-desktop-full.png`
- `screenshots/JazzHQ-Agent-desktop-decision-tool.png`
- `screenshots/JazzHQ-Agent-mobile-hero.png`
- `screenshots/JazzHQ-Agent-mobile-full.png`
- `screenshots/JazzHQ-Agent-mobile-decision-tool.png`
- `screenshots/JazzHQ-Agent-mobile320-hero.png`

## Additional completed static checks

- ✅ All seven current TS/TSX source files pass TypeScript transpiler syntax/JSX diagnostics.
- ✅ `src/lib/decision.ts` passes strict isolated `tsc` typechecking.
- ✅ Local SVG parses as XML, PDF has four readable pages, all nine editorial sections are present in the preview markup.
- ✅ Scan of `src/` shows no analytics/tracking calls, browser storage use or network request code.
- ⚠️ Attempted online `npm install` also failed due to DNS `EAI_AGAIN` for registry.npmjs.org. Full Next dependency and production build validation must occur in a network-enabled environment.
