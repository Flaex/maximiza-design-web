# Phase 1 – Orientation Pass
**Project:** Maximiza Casa de Bolsa – Marketing Website
**Pages reviewed:** 9 (Inicio, Empresa, Servicios, Blog, Blog-detalle, Contacto, Registro, Registro-persona-natural, Registro-persona-juridica, Responsabilidad-social)
**Content reference:** Contenido web Maximiza 2026 (Figma).pdf
**Designer:** Novanet Studio
**Review date:** 2026-02-26

---

## 1. Visual Identity & Brand Motifs

### Color Palette
| Role | Color | Usage |
|---|---|---|
| Brand primary | Deep forest green (~`#1B5E35`) | CTAs, nav accents, feature section backgrounds, tags/pills |
| Brand accent | Gold/amber (3D renders) | Decorative sculptures — no flat hex equivalent; rendered objects |
| Surface / hero bg | White (`#FFFFFF`) | Hero sections, content sections |
| Surface light | Off-white / very light gray | Alternating content sections |
| Dark footer bg | Dark charcoal (~`#1A1A1A` / `#222`) | Footer background |
| Body text | Near-black (~`#1A1A1A`) | Paragraph text |
| White text | `#FFFFFF` | Text on dark green sections and footer |

### Recurring Decorative Motif — Gold 3D Animal Sculptures
Each page hero uses a distinct gold low-poly/metallic 3D animal sculpture as the primary visual accent. This is a defining brand element:

| Page | Sculpture |
|---|---|
| Inicio | Bull (toro) |
| Empresa | Bear (oso) |
| Servicios | Owl (búho) |
| Blog | Piggy bank (alcancía) |
| Blog-detalle | _(no sculpture — full hero photo)_ |
| Contacto | Eagle (águila) |
| Registro | Bull/panther (large, standing) |
| Registro-persona-natural | Plant/sprout (planta) |
| Registro-persona-juridica | Buildings/skyline |
| Responsabilidad-social | Dolphin or swan (gold, stylized) |

The plant and buildings sculptures are also used as selector icons on the Inicio, Servicios, and Registro pages to represent "Persona Natural" and "Persona Jurídica" respectively — dual role (decorative + functional).

---

## 2. Typography

Based on visual inspection (typeface identification at mockup resolution):
- **Family:** Modern geometric sans-serif — appearance consistent with Inter, Poppins, or similar
- **Hierarchy levels visible:**
  - H1 (hero headline): Large, bold, dark — ~40–52px equivalent
  - H2 (section titles): Bold, dark — ~28–36px equivalent
  - H3 (card/subsection titles): Semi-bold — ~18–22px equivalent
  - Body: Regular weight, comfortable line height — ~16px equivalent
  - Small / caption: Labels, nav items, tags — ~12–14px equivalent
- **Color:** Dark (near-black) on light backgrounds; White on dark green backgrounds
- **Note:** Exact typeface must be confirmed from Figma source file

---

## 3. Navigation Structure

### Main Navigation (consistent across all pages)
```
[Maximiza logo]  LA EMPRESA  SERVICIOS  BLOG  CONTACTO  [Registrarse | Iniciar sesión]
```
- Logo: Top-left
- Main links: Center-left
- Auth actions: Top-right (`Registrarse` / `Iniciar sesión`)
- Active state: Green accent (underline or text color change)
- Background: White, no visible border/shadow on most pages

### Pages NOT in main navigation
- **Responsabilidad Social** — not in the top nav; appears as footer link only
- **Registro / sub-flows** — accessed via CTAs on Servicios; top nav remains present but no item is highlighted

---

## 4. Footer Structure (consistent across all pages)

```
[Maximiza logo]

Enlances directos    Enlances usuarios    Enlances de interés
La empresa           Registro             Sunaval
Servicios            Iniciar sesión       Bolsa de valores de Caracas
Blog                 Contacto             Sitcot
Responsabilidad      —                    Caja venezolana de valores

[phone] [address icon] [email]   [social icons]

© 2026 Maximiza Casa de Bolsa | Derechos reservados | Diseñado por [Novanet]
```
- Background: Dark charcoal
- All text: White
- 3-column link grid + full-width contact bar below
- "Designed by Novanet" credit visible

---

## 5. Layout Architecture

### Grid
- Appears to be designed for wide desktop (~1280–1440px)
- Content uses a centered container with generous left/right margins
- No explicit grid annotations visible; columns inferred from content arrangement

### Section Pattern
Nearly every page follows this repeating section pattern:

```
[Hero section]          White bg, large headline + description + CTA + gold sculpture (right)
[Feature/intro]         White or light bg, centered or two-column text
[Dark feature]          Deep green bg, white text, service/feature cards
[Supporting content]    White bg, images + text blocks
[Footer]                Dark charcoal
```

### CTA Button Style
- Background: Deep green (brand primary)
- Text: White
- Icon: Checkmark (✓) on most CTAs, right-arrow on some
- Border-radius: Rounded (pill or moderate radius)
- Two sizes observed: Standard (nav/hero) and small (card-level)

---

## 6. Page Inventory

| # | File | Page Name | Nav Active | Hero Sculpture | Sections |
|---|---|---|---|---|---|
| 1 | Inicio.png | Home | — | Bull | 4 content + footer |
| 2 | Empresa.png | La Empresa | LA EMPRESA | Bear | 7 content + footer |
| 3 | Servicios.png | Servicios | SERVICIOS | Owl | 3 content + footer |
| 4 | Blog.png | Blog | BLOG | Piggy bank | 3 content + footer |
| 5 | Blog-detalle.png | Blog Artículo | BLOG | (photo) | 2 content + footer |
| 6 | Contacto.png | Contacto | CONTACTO | Eagle | 3 content + footer |
| 7 | Registro.png | Registro | — | Bull/panther | 2 content + footer |
| 8 | Registro-persona-natural.png | Registro PN | — | Plant | 3 content + footer |
| 9 | Registro-persona-juridica.png | Registro PJ | — | Buildings | 3 content + footer |
| 10 | Responsabilidad-social.png | Resp. Social | — (footer link) | Dolphin/swan | 4 content + footer |

---

## 7. Overall Design Assessment

The design is coherent and consistently applied across all 10 pages. The financial services positioning is clearly communicated through:
- The gold 3D sculpture motif (prestige, uniqueness)
- The deep green palette (trust, stability, growth)
- Clean white content areas (clarity, transparency)
- Structured, information-dense sections without feeling cluttered

The design system appears production-ready from a visual language standpoint. Detailed per-page and consistency observations follow in phases 2 and 3.
