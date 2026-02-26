# Phase 3 – Cross-Page Consistency Audit
**Project:** Maximiza Casa de Bolsa
**Review date:** 2026-02-26

This audit compares all 10 pages against each other to surface visual and structural inconsistencies. Items are classified as:
- ✅ **Consistent** — same treatment across all applicable pages
- ⚠️ **Variation** — differs across pages; may be intentional or may need alignment
- ❌ **Inconsistency** — unambiguous mismatch that should be resolved before implementation

---

## 1. Navigation

| Element | Observation | Status |
|---|---|---|
| Nav structure | Identical across all 10 pages: Logo + 4 links + Auth actions | ✅ |
| Nav active state | Correct page highlighted in green on pages that are in the nav | ✅ |
| Registro pages (3) | No nav item highlighted — correct, as Registro is not in nav | ✅ |
| Responsabilidad social | No nav item highlighted — correct, accessed via footer | ✅ |
| Nav background | White, consistent | ✅ |

---

## 2. Footer

| Element | Observation | Status |
|---|---|---|
| Structure | Identical: 3-col links + contact bar + copyright | ✅ |
| Background | Dark charcoal — consistent | ✅ |
| "Diseñado por Novanet" credit | Visible on all pages | ✅ |
| Footer links | Appear consistent — Responsabilidad Social appears as footer link | ✅ |

---

## 3. Hero Section Pattern

| Element | Observation | Status |
|---|---|---|
| Layout | 2-col (text left / sculpture right) consistent across pages 1–7, 10 | ✅ |
| Blog-detalle | Departs from hero pattern — uses full editorial photo. Intentional for article context | ⚠️ Intentional |
| Registro sub-pages (PN, PJ) | Also depart from hero pattern — use page-tag pill + step cards instead. Intentional for form flow | ⚠️ Intentional |
| Hero background | White on all applicable pages | ✅ |
| Headline size | Appears consistent across hero sections | ✅ |
| CTA presence | All hero sections have a CTA button except Blog-detalle (content page) | ✅ |

---

## 4. Gold 3D Sculpture Usage

| Element | Observation | Status |
|---|---|---|
| One sculpture per page | Each main page has a distinct sculpture — no repeats across marketing pages | ✅ |
| Plant + buildings dual role | Used both as hero accents and as selectors (Inicio, Servicios, Registro) | ✅ Intentional dual-use |
| Sculpture position | Consistently positioned right of hero text | ✅ |
| Sculpture on dark bg | Not used on dark green sections — sculptures appear on white heroes only | ✅ |

---

## 5. CTA Button Style

| Element | Observation | Status |
|---|---|---|
| Color | Deep green — consistent | ✅ |
| Text color | White — consistent | ✅ |
| Icon | Checkmark (✓) on hero and primary CTAs | ✅ |
| Size variations | Two apparent sizes: hero (larger) and card-level (smaller) — appropriate | ✅ Intentional |
| "Quiero registrarme" CTAs | Servicios page — green, consistent | ✅ |
| Ghost/secondary buttons | Not observed in mockups — none appear to exist in this design | ⚠️ Note for implementation: confirm no secondary button variant exists |

---

## 6. Dark Green Feature Sections

| Page | Dark green section content | Status |
|---|---|---|
| Inicio | 3 service cards (photo + title + desc) | ✅ |
| Empresa | Founding statement text (centered) | ✅ |
| Empresa | Values icons grid | ✅ |
| Servicios | 3 service cards (same pattern as Inicio) | ✅ |
| Blog | "Todos los artículos" banner label only | ✅ |
| Contacto | Contact form section (dark photo background — not green) | ⚠️ **Variation**: Contacto uses a dark *photo* background for the form section, not the flat brand green used elsewhere. Appears intentional for visual distinction. Confirm with designer. |
| Registro-PN / PJ | Multi-step form section | ✅ |
| Responsabilidad-social | RSC section with photos | ✅ |

---

## 7. Service Cards (Intermediación / Finanzas / Estructuración)

These 3 cards appear on both Inicio and Servicios.

| Element | Inicio | Servicios | Status |
|---|---|---|---|
| Card order | Intermediación → Finanzas → Estructuración | Intermediación → Finanzas → Estructuración | ✅ |
| Card photos | Present | Present | ✅ |
| Card description length | Appears shorter (teaser) | Appears longer (full description) | ⚠️ **Intentional variation** — verify this is the case at full resolution. Inicio = summary; Servicios = full detail. Must match PDF specifications for each page. |

---

## 8. Persona Natural / Persona Jurídica Selector Pattern

Used on three pages with slight variations:

| Page | Context | CTA text | Status |
|---|---|---|---|
| Inicio | Informational — shows user profiles | Label only (Persona natural / Persona jurídica) | ✅ |
| Servicios | Action — starts registration | "Quiero registrarme ✓" (2 separate buttons) | ✅ |
| Registro | Decision — select registration type | "Selecciona una opción para comenzar" (no CTA button, card is the CTA) | ✅ |

The pattern escalates appropriately from informational → action → decision. Visually consistent.

---

## 9. Page Tag Pills (Registration Flow)

| Element | Persona Natural | Persona Jurídica | Status |
|---|---|---|---|
| Pill color | Green | Green | ✅ |
| Pill text | "Persona Natural" | "Persona Jurídica" | ✅ |
| Position | Top of page, above steps | Top of page, above steps | ✅ |
| Page subtitle | Present | Present | ✅ |

---

## 10. Step Numbering & Cards (Registration Flow)

| Element | Persona Natural | Persona Jurídica | Status |
|---|---|---|---|
| Number of steps | 3 | 3 | ✅ |
| Step card layout | Numbered badge + photo | Numbered badge + photo | ✅ |
| Step 1 name | Planilla de la CVV | Planilla de ATD | ⚠️ Expected difference (different forms for each type). Confirm both form names are correct. |
| Step 2 name | Registro en línea | Registro en línea | ✅ |
| Step 3 name | Envío de recaudos | Envío de recaudos | ✅ |

---

## 11. Multi-Step Form (Registration)

| Element | Persona Natural | Persona Jurídica | Status |
|---|---|---|---|
| Section heading | "Comienza completando el formulario de registro" | "Comienza completando el formulario de registro" | ✅ |
| Form step tabs | ~8 numbered tabs visible | ~8 numbered tabs visible | ✅ |
| First step content | Investor contract acceptance (PN) | Brokerage contract acceptance (PJ) | ✅ Correct differentiation |
| Background | Dark | Dark | ✅ |

---

## 12. Typography Consistency

At the available image resolution, typography appears consistent across pages:
- Hero H1 size and weight appear uniform
- Section H2 titles appear uniform
- Body text appears consistent
- ✅ No obvious type inconsistencies detected

**Note:** Exact type scale values (px/rem, weights, line-heights) must be confirmed from Figma source — the image resolution does not allow precise measurement.

---

## 13. Structural Asymmetries (By Design)

These are differences between pages that are intentionally asymmetric and should be preserved:

| Item | Description |
|---|---|
| Empresa page length | Significantly longer than all other pages (7 content sections vs avg 3–4). Appropriate given the depth of company information. |
| Blog-detalle hero | Uses editorial photo, not sculpture. Correct for article context. |
| Registro sub-pages | Omit the standard hero + sculpture pattern. Correct for focused form flow. |
| PJ Requisitos section | Additional section not present on PN. Appropriate — PJ documentation is more complex. |
| Contacto form background | Uses dark photo, not flat green. Appropriate visual distinction for the form. |
| Responsabilidad Social | Not in main nav — accessed via footer only. Correct per information architecture. |

---

## Summary: Items Requiring Pre-Implementation Resolution

### Must Fix (❌)
| # | Issue | Page | Action |
|---|---|---|---|
| 1 | "SNV" must be corrected to "SUNAVAL" | Registro | Fix in Figma + propagate to implementation |

### Needs Verification Against Figma Source (⚠️)
| # | Issue | Page | Action |
|---|---|---|---|
| 2 | Hero headline — confirm "Navegamos la Complejidad." is present as first line | Inicio | Open Figma, check text layer |
| 3 | Hero headline — confirm "corporativa" appears at end | Contacto | Open Figma, check text layer |
| 4 | Form field label — confirm "Nombre y Apellido" vs "Nombre" | Contacto | Confirm intended label with content doc |
| 5 | Confirm all 7 partner logos present in Empresa aliados grid | Empresa | Open Figma, count logo items |
| 6 | Confirm team member role titles appear on cards | Empresa | Open Figma, inspect card text |
| 7 | Confirm service card descriptions differ (longer on Servicios) | Servicios vs Inicio | Open Figma, compare text layers |
| 8 | Confirm "Planilla de ATD" step name is correct | Registro-PJ | Confirm with client |
| 9 | Fax contact info — confirm current/active | Contacto | Confirm with client |
| 10 | Confirm Contacto form uses dark photo bg intentionally | Contacto | Verify with designer |

### Expected Placeholder Content (🔲 — replace before launch)
| # | Item | Page |
|---|---|---|
| 11 | 8/9 blog article cards | Blog |
| 12 | Full article body | Blog-detalle |
