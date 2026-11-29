# UI Context

## Theme — light mint workspace, teal action, ink data

SHAKE runs on **Tabler 1.7.5** (Bootstrap 5), bundled offline under `static/vendor/tabler/` and themed by `static/css/shake-theme.css` (loaded right after `tabler.min.css` and `tabler-icons.min.css` in `templates/base.html`). The visual source of truth is the set of finalized reference screens kept locally (untracked) in `ui/screens/` (`01-login.png` … `19-password-errors.png`, plus `shake-landing-full.png` for the public landing page). The theme replaced the earlier "Settle" palette (Deep Hull sidebar, Manifest Paper ground, Inter body text) on `ui/mockup-redesign`.

The look: a near-white canvas with a soft mint glow at the top, a light mint sidebar, white cards with a hairline border and a faint shadow, teal for every action and for settled data, ink for text and figures, coral only for failures, and amber only for "Needs review".

### Tokens

All colors are CSS custom properties in the `:root` block of `shake-theme.css`. **Raw hex or `rgba()` values appear only in that block**; every other rule uses `var(--shake-*)`, and templates never carry inline `style=""` attributes or colors. Tabler's own tokens are mapped onto them (`--tblr-primary` / `info` / `success` = teal, `warning` = review, `danger` = danger text), so Tabler utilities follow the palette.

| Group | Token | Value | Use |
| --- | --- | --- | --- |
| Ink | `--shake-ink` | `#0E2433` | Headings, KPI figures, mono values, avatar fill |
| | `--shake-ink-2` | `#1B2E3B` | Body copy, labels, button text |
| | `--shake-ink-3` | `#3A4C58` | Fieldset legends, section labels, chip text |
| | `--shake-slate` | `#4F5F6A` | Neutral pill text |
| | `--shake-nav` | `#3E5561` | Idle sidebar links |
| | `--shake-muted` | `#5B6A74` | Secondary text: subtitles, captions, table headers, breadcrumb parents |
| | `--shake-faint` | `#66747E` | Timestamps, placeholders, "Never", zero counts |
| | `--shake-rail-label` | `#4F6670` | Sidebar group headings |
| | `--shake-icon` | `#6B7A85` | Idle icons (non-text) |
| Teal | `--shake-teal` | `#13707C` | Primary buttons, links, meter bars, focus ring, brand waves |
| | `--shake-teal-deep` | `#0D5A63` | Hover / pressed, active nav, pill and chip text, admin role chip |
| | `--shake-teal-tint` / `-tint-2` | `#EFF7F6` / `#E3F0EE` | Pills, icon wells, equipment chips, archived banner / destination leg |
| | `--shake-teal-ring` | `#268B98` | Password-rule ring bullets |
| | `--shake-mint` | `#5ED3C0` | Offline-engine status dot, the mark's settled row, in-progress pill dot |
| | `--shake-cta-from` → `--shake-cta-to` | `#198390` → `#106771` | Teal gradient: upload CTA, profile identity card |
| | `--shake-mint-bright` | `#8DE8DA` | Large accent headline text on the landing security band (≥ 3.5 : 1) |
| | `--shake-on-teal-soft` | `#D8F0ED` | Body copy on the teal → teal-deep band and step card (≥ 4.6 : 1, also on its glass cards) |
| Surfaces | `--shake-canvas` | `#FBFCFC` | Page ground (below the glow) |
| | `--shake-glow-1` / `-2` | `#E2F1EE` / `#C8EBE5` | Canvas glow (top left / top right) |
| | `--shake-rail-top` → `--shake-rail-bottom` | `#E7F3F1` → `#CBE3E2` | Sidebar and guest brand panel gradient |
| | `--shake-surface` | `#FFFFFF` | Cards, inputs |
| | `--shake-sunken` | `#FAFBFB` | Table heads, form footers, meta strip footer row, kbd |
| | `--shake-neutral-tint` / `-2` | `#F1F4F5` / `#F4F6F7` | Carrier chips, neutral pill / port chips |
| | `--shake-track` | `#D5DCDF` | Empty meter track, neutral meter segment |
| Lines | `--shake-line` | `#ECEFF1` | Card borders, dividers |
| | `--shake-line-soft` | `#F3F5F6` | Table row dividers, segmented control |
| | `--shake-line-input` | `#DDE3E6` | Inputs and quiet buttons |
| | `--shake-line-strong` | `#C9D2D6` | Hover border on quiet controls, dropzone |
| | `--shake-rail-line` | `#D7E9E6` | Sidebar edge and dividers |
| Danger | `--shake-danger` | `#E8664A` | Failed meter segment, failure icons |
| | `--shake-danger-text` | `#C24A31` | Failed pill text, field errors, outline danger buttons |
| | `--shake-danger-strong` / `-body` | `#A33A24` / `#A8594A` | Error alert title / detail |
| | `--shake-danger-tint` / `-bg` / `-line` | `#FDF1EE` / `#FFF6F3` / `#F5D6CE` | Pill and icon well / alert and invalid dropzone / alert border |
| | `--shake-invalid` / `-ring` | `#E2826D` / `#FDEFED` | Invalid control border / 3px ring |
| Review | `--shake-review` | `#9A6400` | "Needs review" text |
| | `--shake-review-tint` / `-row` / `-bar` | `#FEF5E2` / `#FFFAEE` / `#E2AE3C` | Review pill / review row tint / left bar |

Derived tokens: `--shake-*-rgb` channels, `--shake-teal-line` (teal at 0.22), `--shake-on-teal-*` (white and translucent whites on the teal gradient, incl. `-glass` at 0.07 for the landing band cards), `--shake-focus-ring`, `--shake-shadow-card` / `-raised` / `-menu` / `-primary` / `-cta` / `-overlay` / `-shot` (landing product preview) / `-lift` and `-primary-lift` (hover lifts), the motion tokens `--shake-ease-settle`, `--shake-duration-micro` and `--shake-duration-enter`, `--shake-scrim` (hover-rail scrim) and `--shake-scrim-drawer`.

**Contrast:** every grey that carries text passes WCAG AA (4.5 : 1) on the surfaces it is used on, including the mint glow. Where the sampled reference grey was lighter (timestamps and breadcrumb parents `#A3AEB5`, placeholders `#98A4AC`, captions `#73828C`), it was darkened along the same hue to `--shake-faint` / `--shake-muted`. Input borders (`#DDE3E6`) follow the reference screens; a focused field gets the teal border and ring, and an invalid field the coral border, ring, icon, and message.

### Shape, spacing, elevation

| Context | Value |
| --- | --- |
| Cards | 16px radius (`--shake-radius-card`), `--shake-line` hairline, `--shake-shadow-card` |
| Wells, alerts, dropzone, rules boxes | 12px (`--shake-radius-well`) |
| Buttons and inputs | 8px (`--shake-radius-control`), 40px control height |
| Chips | 6px (`--shake-radius-chip`); pills and tags fully rounded |
| Inline edge | `--shake-pad-x` 1.5rem for every card header, body, toolbar, list and table edge; form fieldsets 1.75rem from 768px |
| Page gutter | `--tblr-page-padding` 1rem (phones) · 2rem (768px+) · 3rem (1200px+); the content column caps at 82rem |

Primary buttons carry a soft teal glow (`--shake-shadow-primary`); the upload CTA and identity card a deeper one (`--shake-shadow-cta`).

## Brand Mark

- Three strokes on a **64 × 64** grid, `stroke-width 6`, round caps, 14 units apart: a rough wave (the raw carrier PDF), a calmer wave (extraction), and a flat divided row (field | value). On light surfaces the waves are **teal** and the settled row **mint**; on the teal gradient everything is white.
- Wordmark: `SHAKE` in Manrope ExtraBold 800, uppercase, `letter-spacing: 0.16em`.
- Inline SVG partials (they inherit tokens and fonts): `partials/shake_mark.html` (`tone` light | tide; `hull` is an alias of light kept for old call sites; `crop` trims clear space), `partials/shake_lockup.html` (`tone`, `scale` sm/lg, optional `href`), `partials/shake_state.html` (`raw` / `shake` / `structured` glyphs).
- Static files in `static/img/`: `shake-mark.svg` (light), `shake-mark-tide.svg` (white), `favicon.svg` (ink rounded square, white wave, mint row; middle stroke dropped for ≤ 32px), `shake-state-raw.svg`, `shake-state-structured.svg`.
- Never add symbols (anchors, ships, padlocks, sparkles), never drop the settled row, never rotate, stretch, or animate the strokes upward.

## Typography

Everything is bundled under `static/fonts/` as SIL OFL 1.1 WOFF2 (latin + latin-ext, `font-display: swap`); there is no Google Fonts or CDN request.

- **Manrope** (500 · 600 · 700 · 800) is the whole interface: body 500, labels/buttons/card titles 600–700, H1 and figures 800.
- **JetBrains Mono** (400 · 500) is reserved for extracted and identifying values: contract and batch numbers, UN/LOCODE ports, ISO equipment, carrier codes, currencies and amounts, SHA-256 hashes, usernames, emails and phone numbers on the profile, timestamps in audit tables, token prefixes, and identifier inputs (`.shake-input-code` uppercase codes, `.shake-input-mono` contract numbers / template versions / dates).
- Error pages cannot load static files and fall back to the system sans stack.

| Role | Size / line height | Token / class |
| --- | --- | --- |
| Hero KPI figure | 40 / 48, 800 | `--shake-text-3xl`, `.shake-kpi-figure-xl` |
| KPI figure | 30 / 40, 800 | `--shake-text-kpi`, `.shake-kpi-figure` |
| H1 | 28 / 36, 800, −1.5% | `--shake-text-2xl`, `h1` |
| Large card title | 22 / 28, 700 | `--shake-text-xl` ("1 failed upload", identity name) |
| Card title (H2) | 17 / 24, 700 | `--shake-text-lg`, `h2` |
| Body, nav, controls | 15 / 22.5, 500 | `--shake-text-base` |
| Table cells, labels, buttons | 14 | `--shake-text-md` |
| Secondary, help, errors | 13 / 20 | `--shake-text-sm` |
| Pills, chips, captions | 12 | `--shake-text-xs` |
| Uppercase labels and table headers | 11, 700, +8% | `--shake-text-2xs`, `.shake-label`, `.shake-meta-key`, `.shake-form-block-title`, `th` |

`font-variant-numeric: tabular-nums` is on for tables, pills and counters.

## Shell (`templates/base.html`)

- **Sidebar (`.shake-rail`)** — light mint gradient, 1px mint edge. Lockup at the top; uppercase group headings (Workspace, Administration for admins, Account); links with a 20px Tabler icon. The active link is a **white raised pill** with teal-deep text and a teal icon. The footer shows a mint status dot with "Offline engine ready / Nothing leaves this device".
  - **Pinned by default (≥ 992px):** 240px, and the workspace reserves 240px.
  - **Unpinned** (pin button; `localStorage` `shake.sidebar.pinned` = `"0"`, applied before first paint as `html.shake-rail-collapsed`): a 72px rail with centered icons and hairlines in place of headings. Hover (120ms intent delay) or keyboard focus expands it **over** the canvas to 248px with a soft scrim and the pin button, as in reference screen 17. The pin button stays hidden on a pinned sidebar until it is hovered or focused.
  - **Below 992px:** a slide-over drawer opened from the top row, with a backdrop; the workspace behind it is `inert`; Escape or the backdrop closes it and returns focus.
  - Navigation: Dashboard (encoders), Contracts, Upload PDF · Admin overview, Carriers (admins) · Profile, Sign out (`POST`).
- **Top row (`.shake-topbar`)** — transparent on the glow: the breadcrumb (`{% block breadcrumb %}`, `<li>` items only) on the left; "Hi, {first name}", the role in plain text, and a dark rounded-square avatar on the right, linking to the profile. Below 992px the drawer toggle and small lockup lead the row and the breadcrumb drops to its own line.
- **Page header (`.shake-page-head`)** — H1 + one-line muted subtitle on the left, actions on the right.
- **Footer** — "**SHAKE** · Structured Handling and Automated Knowledge Extraction" | "Data stays on this workstation" (guest pages: lock icon + "Local workstation").
- **Alerts (`includes/messages.html`)** — rendered after the page header (`{% block messages %}` in `base.html`; pages that place alerts themselves empty that block and include the partial, e.g. inside a narrow form column). Each message shows a bold **title** (its first sentence) and a lighter **detail** line (the rest), via the presentation-only filters in `dashboard/templatetags/shake_ui.py`; message text in views is unchanged. On a page with an invalid bound `form`, an error alert whose detail is a generic "review the errors below" reads "Please review and fix the N highlighted fields below." (or "Please fix the highlighted field below."); `summary_detail` overrides it (the upload page uses "Select at least one contract PDF, then start extraction again."). Colors: success/info teal tint, warning amber, error coral.

## Components

- **Cards** — `.card` with `card-header` (title + `.shake-card-sub`, optional `.shake-count` or `.shake-card-link` "View all →" on the right). `.shake-card-header-flush` drops the header divider when a toolbar or list continues the header.
- **Pills (record state only)** — `.shake-pill` + `-verified` (teal tint: Extracted, Completed, Active, Verified), `-neutral` (grey: Archived, Inactive, Revoked), `-rejected` (coral: Failed, Cancelled), `-review` (amber: Needs review), `-info` (teal outline + mint dot: Pending, Parsing, Stitching, Running). `includes/status_badge.html` renders `DocumentFile` / `ProcessingJob` statuses in sentence case ("Extracted").
- **Role chips** — `badge-role-encoder` (teal tint) and `badge-role-admin` (teal-deep fill); translucent white on the teal identity card.
- **Data chips (mono)** — `shake-chip-port`, `-equipment` (teal tint + hairline), `-carrier` (neutral grey), `-format` (white outline: XLSX/CSV, transport modes), `-muted` (template versions, token prefixes, engine version), `-verified` / `-review` (dot-less teal / amber value chips such as "Verified 0.962"), `-lg` for side-card lists. Leg pills `shake-leg-origin` / `-destination`.
- **Buttons** — `btn-primary` (teal + glow), `btn-outline-secondary` (white, the default quiet action: Cancel, Back, Filter, Edit, Deactivate, CSV/JSON), `btn-outline-danger` (Delete, Revoke), `btn-link-teal` (Reset), `btn-paper` (white on the teal CTA). Icons sit before the label with the button's own gap (no `me-*` utilities). Disabled actions on archived contracts render as `.btn.disabled` with `aria-disabled="true"`.
- **Forms** — `includes/form_field.html`: label (sentence case) with an **"Optional"** tag for non-required fields (no required asterisks), the control, then `includes/field_feedback.html` (`<id>_error` / `<id>_helptext`, the targets of Django's `aria-describedby`; `hide_help=True` lets a page render the help elsewhere with the same id). Invalid controls get the coral border, a 3px ring, an alert-circle in the field (date inputs and password fields keep only their own affordance), and the message with an icon underneath. Django's password-validator help renders as a rules box with ring bullets (two columns under both password fields on register). Password inputs get a show/hide eye toggle from `shake-ui.js` (the input is wrapped, never renamed).
- **Sectioned form card** — `.card.shake-form-card` > `.card-body` (no padding) > `<fieldset class="shake-form-block">` sections divided by hairlines, each with a floated 11px uppercase `<legend class="shake-form-block-title">` and an optional `.shake-form-block-hint`, two-column `.row.g-3` fields, and a sunken `.shake-form-actions` footer (Cancel + primary with a check icon). Form pages sit in a centred `.shake-form-col` (47.5rem; `.shake-form-col-sm` 40rem for the password page) with the page header and alerts.
- **Empty states** — `partials/empty_state.html`: a teal-tint icon well (the Structured glyph, or `icon="ti-…"` such as `ti-zoom-cancel` for no-match), title, next-step message, optional action (`action_style="secondary"` for Reset filters). `compact=True` for side cards and secondary tables.
- **Meters** — `partials/meter_bar.html`: a segmented bar plus dot legend from `dashboard.views.build_segments` (shares rounded to 5%); widths are `.shake-pct-0` … `.shake-pct-100` classes and colors `.shake-tone-teal | mint | danger | neutral` — no inline styles.
- **Lists** — `.shake-doc-list` (dashboard recent contracts, day headers), `.shake-schema-list`, `.shake-mini-list` (side cards), `.shake-kv` (engine key/value rows), `.shake-rule-list` (icon-well rules).
- **Toolbars** — `.shake-table-toolbar`: search with a `/` kbd hint (a clear × replaces it when the contract list has a query), selects, Filter, Reset; `.shake-seg` equipment segmented control (white raised active segment).

JavaScript comes only from the local `tabler.min.js` (dropdowns, alert dismiss) and `static/js/shake-ui.js` (rail pin/drawer, `data-confirm`, copy buttons, `/` search shortcut, live table filters with lane re-grouping, upload dropzone, select-on-focus, password toggles, scroll reveal). Motion: rail width/margins, step highlight settling down from 4px, extracting mark strokes drifting down, plus the landing choreography and hover lifts described under **Motion** below; `prefers-reduced-motion: reduce` disables them.

## Motion

CSS section 18 of `shake-theme.css`; scroll reveal in `shake-ui.js` section 9.

- **Rules.** Every new animation and transition sits inside `@media (prefers-reduced-motion: no-preference)` and animates only `opacity` and `transform`. Easing is `--shake-ease-settle` (`cubic-bezier(0.22, 1, 0.36, 1)`); durations are `--shake-duration-micro` (180ms, hover / focus) and `--shake-duration-enter` (560ms, scroll reveals). Animations use `backwards` fill, so once they finish an element is back on its own resting style and its hover transform still works. The brand lockup and the mark never animate.
- **Landing entrance (from first paint).** The hero sweeps in from the left; the top bar and the product preview are static from first paint.
  - *Dot matrix.* Its 265 dots are grouped in `partials/landing_document_art.html` into twelve column bands, `.shake-dot-col-1` (leftmost) to `.shake-dot-col-12` (rightmost): equal slices of the 484-unit viewBox width, assigned by each dot's `cx`, each keeping its `.shake-art-*` fill groups. The bands form the document column by column (`shake-lp-sweep`: `opacity 0, translateX(-64px) scale(0.72)` → `opacity 1, translateX(0) scale(1)`, 440ms each, delays 50 → 1095ms in 95ms steps), settling at about 1.54s. `.shake-lp-art` and `.shake-lp-hero-art` have `overflow: visible`, so bands entering from the left are never clipped by the SVG box.
  - *Hero copy.* The H1, lede, Get started and proof row glide in from the left alongside it (`shake-lp-glide`: `opacity 0, translateX(-22px)` → `opacity 1, translateX(0)`, 460ms each, at 80 / 220 / 360 / 500ms). The offset comes from `--shake-glide-x` on `.shake-lp-hero-copy` and is capped at the 1.25rem (20px) phone gutter below 768px, so no glyph ever crosses the viewport edge.
- **Scroll reveal.** Elements marked `data-shake-reveal` (landing section heads, step cards, feature and export cards, the Security band, the closing CTA) fade up 16px once when they enter the viewport (`IntersectionObserver`, bottom margin −8%). The hidden state needs `html.shake-reveal-armed`, which the script sets only when the observer exists and reduced motion is off, and it applies to screens only (never print), so without JS every block is visible. Cards that share a row arrive left to right, 90ms apart (two columns at 768px, three at 992px+).
- **Hover lifts (180ms).** Landing buttons, feature / export cards (`.shake-lp-card`) and sidebar links (`.shake-rail-link`) lift `translateY(-1px)` on hover and keyboard focus; landing buttons settle back on `:active`. The deeper shadow (`--shake-shadow-lift`, `--shake-shadow-primary-lift` on primary buttons) and the card's teal border sit on a `::after` layer that fades in, so the shift stays on the compositor and simply appears without motion.

## Page Patterns

- **Public landing (`/`, signed-out visitors; `templates/dashboard/landing.html`, CSS section 16 `.shake-lp-*`)** — standalone page (no rail or top row) on a mint glow that fades to white. Top bar: lockup (links to `/`), in-page links How it works · Features · Export formats · Security (992px+ only), "Sign in" text link and primary "Create account ›". Hero: 52px H1 "Shake the contract loose." with a teal second line "Let the data settle.", lede, primary "Get started" (→ register), three proof items (local parsing, SHA-256, ISO equipment), and the dot-matrix contract illustration (`partials/landing_document_art.html`: a generated 22px-grid SVG whose dots use `.shake-art-*` fills, ink title rows, teal text rows, mint settled row, loose dots shaking off to the right). Product preview: a static, decorative render of the contract detail screen in a white frame (`role="img"` + description), fading out at the bottom; below 992px it drops the mini sidebar, below 768px the action buttons, toolbar, and extra table columns. Sections, each with an eyebrow (`.shake-lp-eyebrow`, teal rule + 11px uppercase) and a 40px heading with a teal phrase: **How it works** (three step cards with dot glyphs from `partials/landing_step_glyph.html`, the middle SHAKE step on the teal gradient, arrows between at 992px+), **Features** (six cards: icon well, title, copy, mono chips), **Export formats** (mint wash; three cards with an ink `.xlsx` / `.csv` / `.json` tag and a check list), **Security** (teal → teal-deep band: headline with a `--shake-mint-bright` phrase, three stats in a `<dl>`, three translucent cards; `#local-api` anchors the loopback card), the closing CTA card (primary Create account + outline Sign in), and a four-column footer (brand, Product, Trust, Account; © year and the mint "Runs locally" status). Every CTA uses `{% url 'login' %}` / `{% url 'register' %}`; section links are in-page anchors with `scroll-margin-top` and smooth scrolling (off under reduced motion). On load the hero dot matrix forms column by column from the left while the hero copy glides in beside it; sections reveal on scroll (see **Motion**). Grids collapse 3 → 2 → 1 (a lone last card spans both columns at tablet width), the steps and the band stack below 992px, and the nav keeps only Sign in + Create account below 992px.
- **Guest (login, register)** — a 500px mint brand panel (lockup, "Shake the contract loose. *Let the data settle.*", product line, Raw → SHAKE → Structured steps with SHAKE current, "Runs locally" note) beside the form column on the glow, with its own footer. Login: H1, subtitle, fields, full-width "Sign in to SHAKE", divider, register link. Register: Identity / Operations / Security sections in one card, full-width rules box, full-width submit, sign-in link. Below 992px the panel becomes a compact header (lockup + headline).
- **Encoder dashboard** — row 1: settled-rows hero (mint wash, 40px figure, "+ N arbitrary charges" tag, "All contracts ↗"), **Needs attention** (failed-upload count, latest file and diagnostic, "Review in contracts →"; or a check well and "No failed uploads"), and the teal **upload CTA** ("Upload Ocean Freight Contract PDF" + white Upload PDF). Row 2: one card with three meters (My batches: processed / in progress / failed; Extracted contracts: extracted / archived; Exports: XLSX / CSV / JSON). Row 3 (8/4): Recent contracts grouped by day ("Today · Sat, Nov 28") with icon well, contract number or "Not extracted", file name, carrier chip, pill, rate-row count, time and an export menu; Output schemas with Active carrier profiles chips. Empty: the structured-glyph empty state with Upload PDF.
- **Admin dashboard** — header with Upload PDF; four KPI cards (first with the mint wash); Recent contracts table (contract + file, carrier, operator, status, started) and Registered SHAKE users (avatar, name, mono username · email, department, batches, role chip, status); side column: Offline engine (status pill, engine + version chip, Status / Latency target rows), Carrier registry ("Template v1.0 · N contracts"), Recent exports.
- **Contract list** — header with Upload PDF; "Extracted contract records" card with count, toolbar (search, status, Filter, Reset), table (mono contract link + file, carrier chip, trade scope, mono validity, base rates, pill, Edit + ⋯ menu with exports and Archive). No match: zoom-cancel empty state with Reset filters. Below: "Recent failed ingestion documents" with count, diagnostic and outline Delete.
- **Contract detail** — header: mono contract number, carrier chip, status pill, carrier · scope subtitle; toolbar: segmented Export XLSX (primary) / CSV / JSON, Edit metadata, Archive. Archived: teal banner "Archived · read-only (BR-09). Rates and metadata can no longer be changed. Exports remain available.", disabled Edit metadata and Add rate row, no Archive or row actions. Metadata strip (Carrier & code + batch, Validity window, Extracted line items, Source file & SHA-256 with copy) + Trade scope & commodity row. **Base ocean freight rates**: toolbar (count, search, equipment segments, confidence select, clear) and a ledger grouped by lane — one `<tr>` per rate (so filters keep working), the lane cell printed on every row but shown only on the first visible row of each lane (`is-lane-first`, re-marked by the script after filtering), amber tint + left bar on review rows, "Stitched across pages" chip. Below the "Surcharges & audit trail" rule: arbitrary charges (leg pills, location chips, mode chips), Processing job history (count, mono timestamps, error detail rows), Export Audit Log.
- **Upload (7 / 5)** — "Select contract files" card: Carrier section, Contract PDFs dropzone (white icon well, "Drop contract PDFs here, or choose files", file summary, Choose files button once enhanced, rules text; dashed coral with the error when invalid), extracting state, sunken footer (hint, Cancel, Start extraction). Right: "What happens to your PDF" numbered steps with a "Current step" chip (step 2 becomes current once files are chosen), and Ingestion rules with icon wells.
- **Forms** — rate row, contract metadata, carrier, profile edit (read-only identity header with avatar, username and role; avatar row), password (stacked fields, divider after the current password): see the sectioned form card above.
- **Profile** — header (Change password, Edit profile); teal identity card (translucent avatar, name, mono @username · department, role chip, Member since / Last signed in) beside "Account and operational details" (Identity and Operations three-column grids); **Local API Tokens** card (endpoints in `<code>`, one-time "Copy your new token now" alert, label input + Generate token on one row, token table with masked-key chip, mono created time, Never / last used, status pill, outline Revoke; empty: "No API tokens yet").
- **Carriers** — header with Add carrier profile; registry card with count, search and status filters, table (code chip, name, template chip, contracts, status pill, Edit and Deactivate / Activate).
- **Errors** — `403.html` uses the shell with a coral-well empty state; `404.html` / `500.html` stay standalone (inline CSS with the same tokens, inline SVG mark, glow background, hardcoded links).

## Copy, Responsive, and Accessibility Conventions

- **Sentence case** for headings, labels, buttons and empty states. Test-anchored strings stay verbatim and are the only Title Case headings: "Upload Ocean Freight Contract PDF" (upload H1 and encoder CTA), "Operations Admin Control Center", "Export Audit Log", "Local API Tokens", plus "No API tokens yet" and "Copy your new token now". (The reference screens show sentence case for the first, third and fourth; the verbatim strings win.)
- Verified at **1440px, 768px and 390px** (the landing page included): no horizontal page overflow; wide tables scroll inside their card (`.table-responsive`); grids collapse (dashboard summary 3 → 2 → 1, meters 3 → 1, KPI strip 4 → 2, profile and upload columns stack below 992px).
- `.shake-table-scroll` caps its height only from 768px (phones scroll the page instead).
- Copy buttons are at least 24px tall (WCAG 2.5.8); icon-only buttons carry `aria-label`s; decorative icons are `aria-hidden`.

## Icons

Tabler Icons webfont (`ti ti-*`, bundled in `static/vendor/tabler/icons/`) for UI affordances only. No icon stands in for the brand mark.
