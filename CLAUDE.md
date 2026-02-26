# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Marketing website for **Maximiza Casa de Bolsa** — a Venezuelan investment brokerage firm founded in 1992. Designed by Novanet Studio. Content defined in `assets/Contenido web Maximiza 2026 (Figma).pdf`.

## Pages

| Page | File | Notes |
|---|---|---|
| Inicio | `Inicio.png` | Home |
| La Empresa | `Empresa.png` | Company/About |
| Servicios | `Servicios.png` | Services |
| Blog | `Blog.png` | Article listing |
| Blog-detalle | `Blog-detalle.png` | Article detail |
| Contacto | `Contacto.png` | Contact form + map |
| Registro | `Registro.png` | Account type selector |
| Registro-Persona-Natural | `Registro-persona natural.png` | Individual registration flow |
| Registro-Persona-Jurídica | `Registro-persona juridica.png` | Corporate registration flow |
| Responsabilidad Social | `Responsabilidad-social.png` | CSR + governance (footer link only, not in main nav) |

## Design System (from mockup review)

- **Primary color:** Deep forest green (~`#1B5E35`)
- **Accent:** Gold/amber — used exclusively as 3D sculptures (no flat color equivalent)
- **Backgrounds:** White (heroes, content), dark charcoal (footer), dark photo (Contacto form section)
- **Typography:** Geometric sans-serif (verify exact typeface from Figma source)
- **CTA buttons:** Green, white text, checkmark (✓) icon, rounded corners
- **Signature motif:** Each page hero features a distinct gold low-poly 3D animal sculpture

## Navigation
```
[Logo]  LA EMPRESA  SERVICIOS  BLOG  CONTACTO  [Registrarse | Iniciar sesión]
```
Registro and Responsabilidad Social are not in the main nav.

## Design Review Docs

Located in `docs/design-review/`:
- `01-orientation.md` — global design system, color, type, layout patterns
- `02-per-page-review.md` — section map and content alignment for each page
- `03-consistency-audit.md` — cross-page consistency and pre-implementation flagged items

## Pre-Implementation Flags

One confirmed content error must be fixed in Figma before implementation:
- **Registro page:** "SNV" → must read **"SUNAVAL"** (Superintendencia Nacional de Valores)

Several items require verification against the Figma source file — see `03-consistency-audit.md` for the full list.

## Client Constraints

- Client has already approved and reviewed these designs — no disruptive visual changes
- Preserve the 4 NGO logos on Responsabilidad Social exactly as designed (per PDF design note)
- Blog article cards are Lorem ipsum placeholders — real content replaces them before launch
