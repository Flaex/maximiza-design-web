#!/usr/bin/env python3
"""
Genera el PDF de Revisión de Diseño Web de Maximiza
aplicando la plantilla visual de Novanet Studio.
"""
import base64, os
from weasyprint import HTML, CSS

BASE = os.path.dirname(os.path.abspath(__file__))

def img_b64(path):
    with open(path, 'rb') as f:
        data = base64.b64encode(f.read()).decode()
    ext = path.rsplit('.', 1)[-1].lower()
    return f"data:image/{ext};base64,{data}"

logo   = img_b64(f'{BASE}/assets/novanet-logo-extracted-0.png')
footer = img_b64(f'{BASE}/assets/novanet-logo-extracted-1.png')

# ---------------------------------------------------------------------------
# CSS — matching Novanet template exactly
# ---------------------------------------------------------------------------
CSS_STYLE = """
@import url('https://fonts.googleapis.com/css2?family=Red+Hat+Display:ital,wght@0,400;0,500;0,700;0,900;1,400;1,700&display=swap');

@page {
    size: A4;
    margin-top: 30mm;
    margin-right: 20mm;
    margin-bottom: 22mm;
    margin-left: 20mm;

    @top-left {
        content: element(running-logo);
        vertical-align: middle;
    }
    @top-right {
        content: element(running-ruc);
        vertical-align: middle;
    }
    @bottom-center {
        content: element(running-footer);
        vertical-align: bottom;
    }
}

body {
    font-family: 'Red Hat Display', Arial, sans-serif;
    font-size: 11pt;
    color: #3f3f3f;
    line-height: 1.55;
}

/* ── Running elements ── */
#running-logo              { position: running(running-logo); }
#running-logo img          { height: 26px; width: auto; display: block; }
#running-ruc               { position: running(running-ruc); font-size: 9pt; color: #3f3f3f; white-space: nowrap; }
#running-footer            { position: running(running-footer); }
#running-footer img        { width: 170mm; display: block; }

/* ── Document header (first page) ── */
.doc-meta                  { margin-bottom: 10pt; }
.doc-meta .date            { font-size: 11pt; color: #3f3f3f; }
.doc-meta .client          { font-size: 11pt; font-weight: 700; font-style: italic; color: #3f3f3f; }
.doc-title                 { font-size: 18pt; font-weight: 900; color: #3f3f3f; margin: 18pt 0 6pt 0; }
.doc-subtitle              { font-size: 16pt; font-weight: 900; color: #3f3f3f; margin: 0 0 20pt 0; }

/* ── Phase divider ── */
.phase-break               { page-break-before: always; }

/* ── Headings ── */
h1 { font-size: 14pt; font-weight: 900; color: #3f3f3f; margin: 18pt 0 4pt 0; page-break-after: avoid; }
h2 { font-size: 12pt; font-weight: 700; color: #3f3f3f; margin: 12pt 0 3pt 0; page-break-after: avoid; }
h3 { font-size: 11pt; font-weight: 700; color: #3f3f3f; margin: 9pt 0 3pt 0; page-break-after: avoid; }

p  { margin: 4pt 0 6pt 0; }

/* ── Lists ── */
ul { margin: 4pt 0 6pt 16pt; padding: 0; list-style-type: disc; }
ol { margin: 4pt 0 6pt 16pt; padding: 0; }
li { margin-bottom: 3pt; }

/* ── Tables ── */
table        { width: 100%; border-collapse: collapse; margin: 8pt 0 12pt 0; font-size: 10pt; }
thead tr     { background-color: #3d3d3d; color: #ffffff; }
thead th     { padding: 6pt 8pt; text-align: left; font-weight: 700; }
tbody tr:nth-child(odd)  { background-color: #f5f5f5; }
tbody tr:nth-child(even) { background-color: #ffffff; }
tbody td     { padding: 5pt 8pt; border-bottom: 0.5pt solid #e0e0e0; vertical-align: top; }

/* ── Meta info box ── */
.meta-box    { background: #f9f9f9; border-left: 3pt solid #3d3d3d; padding: 7pt 11pt; margin: 0 0 14pt 0; font-size: 10pt; }
.meta-box p  { margin: 2pt 0; }

/* ── Legend box ── */
.legend      { background: #f9f9f9; border-left: 3pt solid #3d3d3d; padding: 6pt 11pt; margin: 8pt 0; font-size: 10pt; }
.legend p    { margin: 2pt 0; }

/* ── Code / nav bar ── */
pre          { font-family: 'Courier New', monospace; font-size: 9pt; background: #f5f5f5; padding: 7pt 10pt; margin: 6pt 0; white-space: pre-wrap; border-left: 2pt solid #cccccc; }

/* ── Status indicators ── */
.ok   { color: #2e7d32; font-weight: 700; }
.warn { color: #e65100; font-weight: 700; }
.err  { color: #c62828; font-weight: 700; }
.ph   { color: #1565c0; font-weight: 700; }

/* ── Summary table for flagged items ── */
.summary-must  { background-color: #fdecea !important; }
.summary-warn  { background-color: #fff8e1 !important; }
.summary-ph    { background-color: #e8f4fd !important; }
"""

# ---------------------------------------------------------------------------
# HTML CONTENT — All three phases in Spanish
# ---------------------------------------------------------------------------
HTML_CONTENT = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<style>{CSS_STYLE}</style>
</head>
<body>

<!-- Running elements (invisible in flow, repeated on every page) -->
<div id="running-logo"><img src="{logo}" alt="Novanet Studio"></div>
<div id="running-ruc">J-315545640</div>
<div id="running-footer"><img src="{footer}" alt="Footer Novanet"></div>

<!-- ════════════════════════════════════════════════════════════
     ENCABEZADO DEL DOCUMENTO
     ════════════════════════════════════════════════════════════ -->
<div class="doc-meta">
  <div class="date">Caracas, 26 de febrero de 2026</div>
  <div class="client">Maximiza Casa de Bolsa</div>
</div>

<div class="doc-title">Revisión de Diseño Web — Maximiza</div>
<div class="doc-subtitle">Informe de Revisión de Páginas — Fases 1 a 3</div>


<!-- ════════════════════════════════════════════════════════════
     FASE 1 — REVISIÓN GENERAL
     ════════════════════════════════════════════════════════════ -->
<h1>I. Fase 1 – Revisión General (Sistema de Diseño)</h1>

<div class="meta-box">
  <p><strong>Proyecto:</strong> Maximiza Casa de Bolsa – Sitio Web de Marketing</p>
  <p><strong>Páginas revisadas:</strong> 10 (Inicio, Empresa, Servicios, Blog, Blog-detalle, Contacto, Registro, Registro-Persona-Natural, Registro-Persona-Jurídica, Responsabilidad-social)</p>
  <p><strong>Referencia de contenido:</strong> Contenido web Maximiza 2026 (Figma).pdf</p>
  <p><strong>Diseñador:</strong> Novanet Studio</p>
  <p><strong>Fecha de revisión:</strong> 26 de febrero de 2026</p>
</div>

<h2>1. Identidad Visual y Motivos de Marca</h2>

<h3>Paleta de Colores</h3>
<table>
  <thead><tr><th>Rol</th><th>Color</th><th>Uso</th></tr></thead>
  <tbody>
    <tr><td>Color primario de marca</td><td>Verde oscuro (~#1B5E35)</td><td>CTAs, acentos de navegación, fondos de secciones destacadas, etiquetas/pills</td></tr>
    <tr><td>Acento de marca</td><td>Dorado/ámbar (renders 3D)</td><td>Esculturas decorativas — sin equivalente hexadecimal plano; objetos renderizados</td></tr>
    <tr><td>Superficie / fondo hero</td><td>Blanco (#FFFFFF)</td><td>Secciones hero, secciones de contenido</td></tr>
    <tr><td>Superficie clara</td><td>Blanco roto / gris muy claro</td><td>Secciones de contenido alternadas</td></tr>
    <tr><td>Fondo oscuro del pie de página</td><td>Carbón oscuro (~#1A1A1A / #222)</td><td>Fondo del pie de página</td></tr>
    <tr><td>Texto de cuerpo</td><td>Casi negro (~#1A1A1A)</td><td>Texto de párrafos</td></tr>
    <tr><td>Texto blanco</td><td>#FFFFFF</td><td>Texto sobre secciones verde oscuro y pie de página</td></tr>
  </tbody>
</table>

<h3>Motivo Decorativo Recurrente — Esculturas Animales 3D Doradas</h3>
<p>Cada sección hero utiliza una escultura animal 3D dorada de bajo poligonaje como acento visual principal. Este es un elemento de marca definitorio. Las esculturas de planta y edificios también cumplen una función doble: se usan como íconos de selección en Inicio, Servicios y Registro para representar «Persona Natural» y «Persona Jurídica» respectivamente.</p>

<table>
  <thead><tr><th>Página</th><th>Escultura</th></tr></thead>
  <tbody>
    <tr><td>Inicio</td><td>Toro</td></tr>
    <tr><td>Empresa</td><td>Oso</td></tr>
    <tr><td>Servicios</td><td>Búho</td></tr>
    <tr><td>Blog</td><td>Alcancía</td></tr>
    <tr><td>Blog-detalle</td><td>(sin escultura — foto editorial de ancho completo)</td></tr>
    <tr><td>Contacto</td><td>Águila</td></tr>
    <tr><td>Registro</td><td>Toro/pantera (grande, de pie)</td></tr>
    <tr><td>Registro-persona-natural</td><td>Planta/brote</td></tr>
    <tr><td>Registro-persona-jurídica</td><td>Edificios/skyline</td></tr>
    <tr><td>Responsabilidad-social</td><td>Delfín o cisne (forma dorada estilizada)</td></tr>
  </tbody>
</table>

<h2>2. Tipografía</h2>
<p>Basado en inspección visual (identificación de tipografía a resolución de maqueta):</p>
<ul>
  <li><strong>Familia:</strong> Sans-serif geométrica moderna — apariencia consistente con Inter, Poppins o similar</li>
  <li><strong>Niveles de jerarquía visibles:</strong>
    <ul>
      <li>H1 (titular hero): Grande, negrita, oscuro — equivalente a ~40–52 px</li>
      <li>H2 (títulos de sección): Negrita, oscuro — equivalente a ~28–36 px</li>
      <li>H3 (títulos de tarjeta/subsección): Semi-negrita — equivalente a ~18–22 px</li>
      <li>Cuerpo: Peso regular, interlineado cómodo — equivalente a ~16 px</li>
      <li>Pequeño / leyenda: Etiquetas, ítems de navegación, tags — equivalente a ~12–14 px</li>
    </ul>
  </li>
  <li><strong>Color:</strong> Oscuro (casi negro) sobre fondos claros; blanco sobre fondos verde oscuro</li>
  <li><strong>Nota:</strong> La tipografía exacta debe confirmarse desde el archivo fuente de Figma</li>
</ul>

<h2>3. Estructura de Navegación</h2>
<h3>Menú Principal (consistente en todas las páginas)</h3>
<pre>[Logo Maximiza]  LA EMPRESA  SERVICIOS  BLOG  CONTACTO  [Registrarse | Iniciar sesión]</pre>
<ul>
  <li>Logo: superior izquierdo</li>
  <li>Enlances principales: centro izquierdo</li>
  <li>Acciones de autenticación: superior derecho (Registrarse / Iniciar sesión)</li>
  <li>Estado activo: acento verde (subrayado o cambio de color del texto)</li>
  <li>Fondo: blanco, sin borde/sombra visible en la mayoría de las páginas</li>
</ul>
<h3>Páginas NO incluidas en el menú principal</h3>
<ul>
  <li><strong>Responsabilidad Social</strong> — no en el menú superior; aparece solo como enlace en el pie de página</li>
  <li><strong>Registro / subflujos</strong> — accesibles mediante CTAs en Servicios; el menú superior permanece pero ningún ítem está resaltado</li>
</ul>

<h2>4. Estructura del Pie de Página (consistente en todas las páginas)</h2>
<pre>[Logo Maximiza]

Enlances directos    Enlances usuarios    Enlances de interés
La empresa           Registro             Sunaval
Servicios            Iniciar sesión       Bolsa de valores de Caracas
Blog                 Contacto             Sitcot
Responsabilidad      —                    Caja venezolana de valores

[teléfono]  [dirección]  [correo]   [íconos sociales]

© 2026 Maximiza Casa de Bolsa | Derechos reservados | Diseñado por Novanet</pre>
<ul>
  <li>Fondo: carbón oscuro; todo el texto: blanco</li>
  <li>Grilla de 3 columnas de enlaces + barra de contacto completa debajo</li>
  <li>Crédito «Diseñado por Novanet» visible en todas las páginas</li>
</ul>

<h2>5. Arquitectura de Diseño</h2>
<h3>Grilla</h3>
<ul>
  <li>Diseñado para escritorio amplio (~1280–1440 px)</li>
  <li>Contenedor centrado con márgenes generosos izquierdo y derecho</li>
  <li>Sin anotaciones explícitas de grilla visibles; columnas inferidas del arreglo de contenido</li>
</ul>
<h3>Patrón de Secciones</h3>
<p>Casi todas las páginas siguen este patrón repetido:</p>
<pre>Sección Hero       → Fondo blanco, título grande + descripción + CTA + escultura dorada (derecha)
Feature/intro      → Fondo blanco o claro, texto centrado o en dos columnas
Feature oscura     → Fondo verde oscuro, texto blanco, tarjetas de servicio/características
Contenido de apoyo → Fondo blanco, bloques de imagen + texto
Pie de página      → Carbón oscuro</pre>
<h3>Estilo de Botón CTA</h3>
<ul>
  <li>Fondo: verde oscuro (primario de marca); texto: blanco</li>
  <li>Ícono: tilde (✓) en la mayoría de los CTAs, flecha derecha en algunos</li>
  <li>Border-radius: redondeado (pill o radio moderado)</li>
  <li>Dos tamaños observados: estándar (navegación/hero) y pequeño (a nivel de tarjeta)</li>
</ul>

<h2>6. Inventario de Páginas</h2>
<table>
  <thead><tr><th>#</th><th>Archivo</th><th>Nombre de Página</th><th>Nav Activo</th><th>Escultura Hero</th><th>Secciones</th></tr></thead>
  <tbody>
    <tr><td>1</td><td>Inicio.png</td><td>Inicio</td><td>—</td><td>Toro</td><td>4 + pie de página</td></tr>
    <tr><td>2</td><td>Empresa.png</td><td>La Empresa</td><td>LA EMPRESA</td><td>Oso</td><td>7 + pie de página</td></tr>
    <tr><td>3</td><td>Servicios.png</td><td>Servicios</td><td>SERVICIOS</td><td>Búho</td><td>3 + pie de página</td></tr>
    <tr><td>4</td><td>Blog.png</td><td>Blog</td><td>BLOG</td><td>Alcancía</td><td>3 + pie de página</td></tr>
    <tr><td>5</td><td>Blog-detalle.png</td><td>Blog Artículo</td><td>BLOG</td><td>(foto)</td><td>2 + pie de página</td></tr>
    <tr><td>6</td><td>Contacto.png</td><td>Contacto</td><td>CONTACTO</td><td>Águila</td><td>3 + pie de página</td></tr>
    <tr><td>7</td><td>Registro.png</td><td>Registro</td><td>—</td><td>Toro/pantera</td><td>2 + pie de página</td></tr>
    <tr><td>8</td><td>Registro-persona-natural.png</td><td>Registro PN</td><td>—</td><td>Planta</td><td>3 + pie de página</td></tr>
    <tr><td>9</td><td>Registro-persona-juridica.png</td><td>Registro PJ</td><td>—</td><td>Edificios</td><td>3 + pie de página</td></tr>
    <tr><td>10</td><td>Responsabilidad-social.png</td><td>Resp. Social</td><td>— (pie de página)</td><td>Delfín/cisne</td><td>4 + pie de página</td></tr>
  </tbody>
</table>

<h2>7. Evaluación General del Diseño</h2>
<p>El diseño es coherente y se aplica de manera consistente en las 10 páginas. El posicionamiento de servicios financieros se comunica claramente a través de:</p>
<ul>
  <li>El motivo de escultura dorada 3D (prestigio, exclusividad)</li>
  <li>La paleta verde oscuro (confianza, estabilidad, crecimiento)</li>
  <li>Áreas de contenido blancas limpias (claridad, transparencia)</li>
  <li>Secciones estructuradas y con información densa sin resultar recargadas</li>
</ul>
<p>El sistema de diseño parece listo para producción desde el punto de vista del lenguaje visual. Las observaciones detalladas por página y de consistencia se presentan en las Fases 2 y 3.</p>


<!-- ════════════════════════════════════════════════════════════
     FASE 2 — REVISIÓN POR PÁGINA
     ════════════════════════════════════════════════════════════ -->
<div class="phase-break"></div>
<h1>II. Fase 2 – Revisión Estructural por Página</h1>

<div class="meta-box">
  <p><strong>Referencia de contenido:</strong> Contenido web Maximiza 2026 (Figma).pdf</p>
  <p><strong>Fecha de revisión:</strong> 26 de febrero de 2026</p>
  <p><strong>Método:</strong> Cada maqueta se comparó con el brief de contenido (PDF). Enfoque: estructura visual, diseño y alineación de contenido. No se sugieren cambios visuales disruptivos — el cliente ya aprobó estas vistas.</p>
</div>

<div class="legend">
  <p><span class="ok">✅</span> Coincide con el brief &nbsp;&nbsp;
     <span class="warn">⚠️</span> Discrepancia menor — requiere confirmación &nbsp;&nbsp;
     <span class="err">❌</span> No coincide claramente con el brief &nbsp;&nbsp;
     <span class="ph">🔲</span> Contenido de marcador de posición (esperado en esta etapa)</p>
</div>

<!-- ── Página 1 ── -->
<h2>Página 1 — Inicio</h2>
<p><strong>Archivo:</strong> Inicio.png &nbsp;|&nbsp; <strong>Nav activo:</strong> Ninguno &nbsp;|&nbsp; <strong>Escultura hero:</strong> Toro dorado</p>

<h3>Mapa de Secciones</h3>
<table>
  <thead><tr><th>#</th><th>Sección</th><th>Diseño</th><th>Fondo</th></tr></thead>
  <tbody>
    <tr><td>1</td><td>Hero principal</td><td>2 col: titular + CTA izquierda / toro derecha</td><td>Blanco</td></tr>
    <tr><td>2</td><td>Intro Empresa</td><td>Bloque de texto centrado + fila de selector de 2 íconos</td><td>Blanco</td></tr>
    <tr><td>3</td><td>Servicios</td><td>Ancho completo, 3 tarjetas de servicio</td><td>Verde oscuro</td></tr>
    <tr><td>4</td><td>Libro</td><td>2 col: texto izquierda / portada derecha</td><td>Blanco</td></tr>
    <tr><td>—</td><td>Pie de página</td><td>Estándar</td><td>Carbón oscuro</td></tr>
  </tbody>
</table>

<h3>Alineación de Contenido</h3>
<ul>
  <li><span class="warn">⚠️</span> <strong>Hero – Titular:</strong> Se muestra «Maximizamos el Valor de su Capital» de forma visible. El PDF especifica «Navegamos la Complejidad. Maximizamos el Valor de su Capital.» — a esta resolución de imagen no se puede confirmar si la primera línea aparece. <strong>Verificar en el archivo Figma fuente.</strong></li>
  <li><span class="ok">✅</span> Botón CTA presente (verde, con tilde ✓)</li>
  <li><span class="ok">✅</span> Escultura del toro dorado posicionada a la derecha</li>
  <li><span class="ok">✅</span> Párrafo introductorio sobre «ecosistema financiero consolidado...» coincide con el texto del PDF</li>
  <li><span class="ok">✅</span> Título «Alcance internacional, ejecución local impecable» coincide con el PDF</li>
  <li><span class="ok">✅</span> Selectores «Persona Natural» (planta) y «Persona Jurídica» (edificios) presentes como tarjetas clicables</li>
  <li><span class="ok">✅</span> Tres tarjetas de servicio: Intermediación bursátil, Finanzas corporativas, Estructuración y colocación de deuda</li>
  <li><span class="ok">✅</span> Sección del libro con título «Memoria y liderazgo intelectual» y portada «Pasado, Presente y Futuro» visible</li>
</ul>

<!-- ── Página 2 ── -->
<h2>Página 2 — La Empresa</h2>
<p><strong>Archivo:</strong> Empresa.png &nbsp;|&nbsp; <strong>Nav activo:</strong> «LA EMPRESA» (acento verde) &nbsp;|&nbsp; <strong>Escultura hero:</strong> Oso dorado</p>

<h3>Mapa de Secciones</h3>
<table>
  <thead><tr><th>#</th><th>Sección</th><th>Diseño</th><th>Fondo</th></tr></thead>
  <tbody>
    <tr><td>1</td><td>Hero principal</td><td>2 col: titular + CTA izquierda / oso derecha</td><td>Blanco</td></tr>
    <tr><td>2</td><td>Sección destacada</td><td>Banner de texto centrado, ancho completo</td><td>Verde oscuro</td></tr>
    <tr><td>3</td><td>Asesoría</td><td>2 col: 2 bloques de texto izquierda / escultura derecha</td><td>Blanco</td></tr>
    <tr><td>4</td><td>Filosofía y ADN</td><td>3 col: Misión / Visión / intro Valores</td><td>Blanco</td></tr>
    <tr><td>5</td><td>Valores</td><td>Grilla de íconos de ancho completo (5 ítems)</td><td>Verde oscuro</td></tr>
    <tr><td>6</td><td>Equipo directivo</td><td>3 sub-secciones: Accionistas / Junta / Comisarios</td><td>Blanco</td></tr>
    <tr><td>7</td><td>Aliados</td><td>Texto centrado + grilla de logos</td><td>Blanco</td></tr>
    <tr><td>—</td><td>Pie de página</td><td>Estándar</td><td>Carbón oscuro</td></tr>
  </tbody>
</table>

<h3>Alineación de Contenido</h3>
<ul>
  <li><span class="ok">✅</span> «Arquitectos de su futuro financiero» — coincide con el PDF</li>
  <li><span class="ok">✅</span> CTA «Configure su estrategia patrimonial» — coincide con el PDF</li>
  <li><span class="ok">✅</span> Párrafo fundacional «Constituidos en 1992...» — coincide con el PDF</li>
  <li><span class="ok">✅</span> «Banca de inversión y asesoría corporativa de clase mundial» — coincide con el PDF</li>
  <li><span class="ok">✅</span> Dos subsecciones: Foco Corporativo Especializado + Ecosistema de Promoción Financiera — ambas presentes</li>
  <li><span class="ok">✅</span> Sección «Filosofía y ADN corporativo» con bloques Misión y Visión visibles</li>
  <li><span class="ok">✅</span> 5 valores representados con íconos dorados sobre fondo verde oscuro — conteo coincide con el PDF</li>
  <li><span class="ok">✅</span> Equipo directivo: 3 sub-secciones (Accionistas, Junta directiva, Comisarios) con el número correcto de personas</li>
  <li><span class="warn">⚠️</span> <strong>Equipo – Roles:</strong> Cada integrante muestra un estilo de etiqueta verde. A esta resolución, verificar que los roles (Presidente, Vicepresidente, Director principal) aparecen en el texto de las tarjetas.</li>
  <li><span class="ok">✅</span> Grilla de logos de socios visible: Intesa Sanpaolo, Credit Suisse/UBS, Morgan Stanley, Oppenheimer presentes</li>
  <li><span class="warn">⚠️</span> <strong>Aliados:</strong> El PDF lista 7 socios. Confirmar que los 7 aparecen en la grilla (Silk Banca de Inversión y Vitral Advisors LLC son los más difíciles de identificar a baja resolución).</li>
</ul>
<p><strong>Nota de diseño:</strong> Esta es la página más larga — 7 secciones de contenido. El diseño en 3 columnas para el equipo directivo usa tarjetas simples de nombre + rol con etiqueta verde.</p>

<!-- ── Página 3 ── -->
<h2>Página 3 — Servicios</h2>
<p><strong>Archivo:</strong> Servicios.png &nbsp;|&nbsp; <strong>Nav activo:</strong> «SERVICIOS» &nbsp;|&nbsp; <strong>Escultura hero:</strong> Búho dorado</p>

<h3>Mapa de Secciones</h3>
<table>
  <thead><tr><th>#</th><th>Sección</th><th>Diseño</th><th>Fondo</th></tr></thead>
  <tbody>
    <tr><td>1</td><td>Hero principal</td><td>2 col: titular + CTA izquierda / búho derecha</td><td>Blanco</td></tr>
    <tr><td>2</td><td>Especialidades financieras</td><td>Ancho completo: título + descripción + 3 tarjetas</td><td>Verde oscuro</td></tr>
    <tr><td>3</td><td>Apertura de cuenta</td><td>Bloque de texto 2 col + 2 tarjetas de selección</td><td>Blanco</td></tr>
    <tr><td>—</td><td>Pie de página</td><td>Estándar</td><td>Carbón oscuro</td></tr>
  </tbody>
</table>

<h3>Alineación de Contenido</h3>
<ul>
  <li><span class="ok">✅</span> «Aceleramos y protegemos el valor de su capital» — coincide con el PDF</li>
  <li><span class="ok">✅</span> CTA «Explore nuestras soluciones financieras ✓» presente</li>
  <li><span class="ok">✅</span> Título «Especialidades financieras integradas» — coincide con el PDF</li>
  <li><span class="ok">✅</span> Tres tarjetas: Intermediación bursátil, Finanzas corporativas, Estructuración y colocación de deuda</li>
  <li><span class="warn">⚠️</span> <strong>Tarjetas – Descripciones:</strong> Las descripciones del brief son más detalladas en Servicios que en Inicio. Verificar que las tarjetas muestren la versión larga de cada descripción, no el texto abreviado de Inicio.</li>
  <li><span class="ok">✅</span> Sección «Apertura Privada de Cuenta de Corretaje» presente con tarjetas PN/PJ y CTAs «Quiero registrarme ✓»</li>
</ul>

<!-- ── Página 4 ── -->
<h2>Página 4 — Blog</h2>
<p><strong>Archivo:</strong> Blog.png &nbsp;|&nbsp; <strong>Nav activo:</strong> «BLOG» &nbsp;|&nbsp; <strong>Escultura hero:</strong> Alcancía dorada</p>

<h3>Mapa de Secciones</h3>
<table>
  <thead><tr><th>#</th><th>Sección</th><th>Diseño</th><th>Fondo</th></tr></thead>
  <tbody>
    <tr><td>1</td><td>Hero principal</td><td>2 col: titular + descripción izquierda / alcancía derecha</td><td>Blanco</td></tr>
    <tr><td>2</td><td>«Todos los artículos»</td><td>Banner de etiqueta de ancho completo</td><td>Verde oscuro</td></tr>
    <tr><td>3</td><td>Grilla de artículos</td><td>Grilla de tarjetas 3×3</td><td>Blanco</td></tr>
    <tr><td>—</td><td>Pie de página</td><td>Estándar</td><td>Carbón oscuro</td></tr>
  </tbody>
</table>

<h3>Alineación de Contenido</h3>
<ul>
  <li><span class="ok">✅</span> «Perspectivas estratégicas y análisis de mercado» — coincide con el PDF</li>
  <li><span class="ok">✅</span> Descripción sobre inteligencia financiera — coincide con el PDF</li>
  <li><span class="ok">✅</span> Primera tarjeta: «Asesoría digital» — contenido real con foto real</li>
  <li><span class="ph">🔲</span> Las 8 tarjetas restantes: títulos y texto «Lorem ipsum» — marcador de posición esperado; los artículos reales reemplazarán estos antes del lanzamiento</li>
  <li><span class="ok">✅</span> Grilla: 3 columnas × 3 filas (9 artículos por página) — densidad adecuada para un listado de blog</li>
</ul>

<!-- ── Página 5 ── -->
<h2>Página 5 — Blog-detalle (Artículo)</h2>
<p><strong>Archivo:</strong> Blog-detalle.png &nbsp;|&nbsp; <strong>Nav activo:</strong> «BLOG» &nbsp;|&nbsp; <strong>Hero:</strong> Foto editorial de ancho completo (sin escultura)</p>

<h3>Mapa de Secciones</h3>
<table>
  <thead><tr><th>#</th><th>Sección</th><th>Diseño</th><th>Fondo</th></tr></thead>
  <tbody>
    <tr><td>0</td><td>Navegación de regreso</td><td>Enlace «← Volver al Blog»</td><td>Blanco</td></tr>
    <tr><td>1</td><td>Titular hero con pregunta</td><td>Titular grande centrado</td><td>Blanco</td></tr>
    <tr><td>2</td><td>Imagen hero</td><td>Foto de ancho completo</td><td>—</td></tr>
    <tr><td>3</td><td>Cuerpo del artículo</td><td>Texto en 2 columnas</td><td>Blanco</td></tr>
    <tr><td>4</td><td>Compartir + regreso</td><td>Íconos sociales + «Volver al blog»</td><td>Blanco</td></tr>
    <tr><td>—</td><td>Pie de página</td><td>Estándar</td><td>Carbón oscuro</td></tr>
  </tbody>
</table>

<h3>Alineación de Contenido</h3>
<ul>
  <li><span class="ok">✅</span> «← Volver al Blog» presente en la parte superior; repetido al final del artículo</li>
  <li><span class="ph">🔲</span> Título hero, subtítulo y cuerpo del artículo son contenido de muestra — esperado (los artículos del blog son contenido dinámico)</li>
  <li><span class="ok">✅</span> Íconos de compartir en redes sociales presentes («Comparte este artículo»)</li>
</ul>
<p><strong>Nota de diseño:</strong> Esta es la única página que se aparta del patrón de escultura hero — usa una foto editorial completa, apropiada para el contexto de artículo. El diseño en 2 columnas ofrece buena legibilidad. Sin sección CTA — enfoque intencional en la lectura del contenido.</p>

<!-- ── Página 6 ── -->
<h2>Página 6 — Contacto</h2>
<p><strong>Archivo:</strong> Contacto.png &nbsp;|&nbsp; <strong>Nav activo:</strong> «CONTACTO» &nbsp;|&nbsp; <strong>Escultura hero:</strong> Águila dorada</p>

<h3>Mapa de Secciones</h3>
<table>
  <thead><tr><th>#</th><th>Sección</th><th>Diseño</th><th>Fondo</th></tr></thead>
  <tbody>
    <tr><td>1</td><td>Hero principal</td><td>2 col: titular + descripción izquierda / águila derecha</td><td>Blanco</td></tr>
    <tr><td>2</td><td>Formulario de contacto</td><td>2 col: etiqueta izquierda / formulario derecha</td><td>Oscuro (foto)</td></tr>
    <tr><td>3</td><td>Mapa + info de contacto</td><td>2 col: mapa izquierda / detalles + dirección derecha</td><td>Blanco</td></tr>
    <tr><td>—</td><td>Pie de página</td><td>Estándar</td><td>Carbón oscuro</td></tr>
  </tbody>
</table>

<h3>Alineación de Contenido</h3>
<ul>
  <li><span class="warn">⚠️</span> <strong>Hero – Titular:</strong> Se muestra «Inicie la estructuración de su nueva estrategia financiera» — el PDF especifica «...estrategia financiera <u>corporativa</u>». La palabra «corporativa» puede estar cortada o ausente. <strong>Verificar en Figma.</strong></li>
  <li><span class="ok">✅</span> Texto descriptivo sobre evaluación confidencial — coincide con el PDF</li>
  <li><span class="ok">✅</span> Etiqueta «Formulario de contacto» y «Envíanos un mensaje a través de este formulario» — coincide con el PDF</li>
  <li><span class="warn">⚠️</span> <strong>Formulario – Campo:</strong> Etiquetado «Nombre y Apellido» — el PDF especifica solo «Nombre». Confirmar la etiqueta correcta con el equipo de contenido.</li>
  <li><span class="ok">✅</span> Campos Email, Mensaje y desplegable «Área específica de interés» presentes — coincide con el PDF</li>
  <li><span class="ok">✅</span> Botón «Enviar ✓» (verde) presente</li>
  <li><span class="ok">✅</span> Mapa embebido de Google Maps (ubicación Caracas), 3 bloques de info de contacto (Instagram, Máster, Fax) con íconos dorados</li>
  <li><span class="ok">✅</span> Dirección: «Avenida Francisco de Miranda, Torre Europa, Piso 2, Oficina E-85 El Rosal, Caracas, Venezuela»</li>
  <li><span class="warn">⚠️</span> <strong>Fax:</strong> El PDF no lista explícitamente el fax en la sección Contacto. Confirmar si el número está vigente con el cliente.</li>
</ul>

<!-- ── Página 7 ── -->
<h2>Página 7 — Registro</h2>
<p><strong>Archivo:</strong> Registro.png &nbsp;|&nbsp; <strong>Nav activo:</strong> Ninguno (flujo de registro) &nbsp;|&nbsp; <strong>Escultura hero:</strong> Toro/pantera dorado grande</p>

<h3>Mapa de Secciones</h3>
<table>
  <thead><tr><th>#</th><th>Sección</th><th>Diseño</th><th>Fondo</th></tr></thead>
  <tbody>
    <tr><td>1</td><td>Hero de bienvenida</td><td>2 col: titular + descripción izquierda / escultura derecha</td><td>Blanco/claro</td></tr>
    <tr><td>2</td><td>Selector de tipo</td><td>Pregunta centrada + 2 tarjetas de selección</td><td>Blanco</td></tr>
    <tr><td>—</td><td>Pie de página</td><td>Estándar</td><td>Carbón oscuro</td></tr>
  </tbody>
</table>

<h3>Alineación de Contenido</h3>
<ul>
  <li><span class="ok">✅</span> «¡Bienvenido a Maximiza Casa de Bolsa!» — mensaje de bienvenida apropiado</li>
  <li><span class="ok">✅</span> Descripción sobre apertura de Cuenta de Corretaje Bursátil presente</li>
  <li><span class="err">❌</span> <strong>Sigla regulatoria:</strong> La maqueta muestra <strong>«SNV»</strong> — la sigla oficial correcta según el PDF y la normativa es <strong>«SUNAVAL»</strong> (Superintendencia Nacional de Valores). Debe corregirse antes de la implementación.</li>
  <li><span class="ok">✅</span> Selector «¿Qué tipo de registro deseas realizar?» con tarjetas «Persona natural» y «Persona jurídica» — consistente con el resto del sitio</li>
  <li><span class="ok">✅</span> Texto de ayuda «Selecciona una opción para comenzar» visible</li>
</ul>

<!-- ── Página 8 ── -->
<h2>Página 8 — Registro-persona-natural</h2>
<p><strong>Archivo:</strong> Registro-persona natural.png &nbsp;|&nbsp; <strong>Nav activo:</strong> Ninguno &nbsp;|&nbsp; <strong>Etiqueta:</strong> Pill verde «Persona Natural»</p>

<h3>Mapa de Secciones</h3>
<table>
  <thead><tr><th>#</th><th>Sección</th><th>Diseño</th><th>Fondo</th></tr></thead>
  <tbody>
    <tr><td>0</td><td>Etiqueta de página</td><td>Pill verde «Persona Natural» + subtítulo</td><td>Blanco</td></tr>
    <tr><td>1</td><td>Proceso de 3 pasos</td><td>3 columnas: tarjetas de pasos con fotos</td><td>Blanco</td></tr>
    <tr><td>2</td><td>Recaudos</td><td>2 col: escultura planta izquierda / lista de requisitos derecha</td><td>Blanco</td></tr>
    <tr><td>3</td><td>Formulario de registro</td><td>Centrado, formulario de múltiples pasos</td><td>Oscuro</td></tr>
    <tr><td>—</td><td>Pie de página</td><td>Estándar</td><td>Carbón oscuro</td></tr>
  </tbody>
</table>

<h3>Alineación de Contenido</h3>
<ul>
  <li><span class="ok">✅</span> 3 pasos con insignias numeradas y fotos</li>
  <li><span class="ok">✅</span> Paso 1: Planilla de la CVV &nbsp;|&nbsp; Paso 2: Registro en línea &nbsp;|&nbsp; Paso 3: Envío de recaudos</li>
  <li><span class="ok">✅</span> «Recaudos para personas naturales» con lista de documentos requeridos</li>
  <li><span class="ok">✅</span> Formulario de múltiples pasos (~8 pestañas numeradas) con aceptación legal como primer paso</li>
  <li><span class="ok">✅</span> Encabezado del formulario: «Aceptación del contrato de cuenta de corretaje bursátil para el Inversor»</li>
  <li><span class="ok">✅</span> Escultura de planta usada como acento de sección — consistente con la identidad visual de PN en todo el sitio</li>
</ul>

<!-- ── Página 9 ── -->
<h2>Página 9 — Registro-persona-jurídica</h2>
<p><strong>Archivo:</strong> Registro-persona juridica.png &nbsp;|&nbsp; <strong>Nav activo:</strong> Ninguno &nbsp;|&nbsp; <strong>Etiqueta:</strong> Pill verde «Persona Jurídica»</p>

<h3>Mapa de Secciones</h3>
<table>
  <thead><tr><th>#</th><th>Sección</th><th>Diseño</th><th>Fondo</th></tr></thead>
  <tbody>
    <tr><td>0</td><td>Etiqueta de página</td><td>Pill verde «Persona Jurídica» + subtítulo</td><td>Blanco</td></tr>
    <tr><td>1</td><td>Proceso de 3 pasos</td><td>3 columnas: tarjetas de pasos con fotos</td><td>Blanco</td></tr>
    <tr><td>2</td><td>Recaudos</td><td>2 col: escultura planta izquierda / lista de requisitos derecha</td><td>Blanco</td></tr>
    <tr><td>3</td><td>Requisitos</td><td>Grilla de requisitos en 2 columnas</td><td>Blanco</td></tr>
    <tr><td>4</td><td>Formulario de registro</td><td>Centrado, formulario de múltiples pasos</td><td>Oscuro</td></tr>
    <tr><td>—</td><td>Pie de página</td><td>Estándar</td><td>Carbón oscuro</td></tr>
  </tbody>
</table>

<h3>Alineación de Contenido</h3>
<ul>
  <li><span class="ok">✅</span> 3 pasos con insignias numeradas y fotos</li>
  <li><span class="warn">⚠️</span> <strong>Paso 1:</strong> «Planilla de ATD» (difiere de PN: «Planilla de la CVV») — diferencia esperada para personas jurídicas. Confirmar que el nombre del formulario ATD es correcto con el cliente.</li>
  <li><span class="ok">✅</span> Paso 2: Registro en línea &nbsp;|&nbsp; Paso 3: Envío de recaudos — coinciden con PN</li>
  <li><span class="ok">✅</span> «Recaudos para personas jurídicas» con lista de documentos</li>
  <li><span class="warn">⚠️</span> <strong>Sección «Requisitos»:</strong> Sección adicional de 2 columnas no presente en PN — intencional dado que PJ tiene documentación más compleja. Confirmar que la asimetría es por diseño.</li>
  <li><span class="ok">✅</span> Formulario de múltiples pasos con encabezado «Aceptación del contrato de cuenta de corretaje bursátil para Persona Jurídica» — correctamente diferenciado de la versión PN</li>
</ul>

<!-- ── Página 10 ── -->
<h2>Página 10 — Responsabilidad Social</h2>
<p><strong>Archivo:</strong> Responsabilidad-social.png &nbsp;|&nbsp; <strong>Nav activo:</strong> Ninguno (enlace de pie de página únicamente) &nbsp;|&nbsp; <strong>Escultura hero:</strong> Delfín/cisne dorado</p>

<h3>Mapa de Secciones</h3>
<table>
  <thead><tr><th>#</th><th>Sección</th><th>Diseño</th><th>Fondo</th></tr></thead>
  <tbody>
    <tr><td>1</td><td>Hero principal</td><td>2 col: titular + descripción izquierda / escultura derecha</td><td>Blanco</td></tr>
    <tr><td>2</td><td>RSC</td><td>2 col: texto izquierda / 3 fotos derecha</td><td>Verde oscuro</td></tr>
    <tr><td>3</td><td>Logos de socios</td><td>Franja de logos centrados (4 ONGs)</td><td>Blanco</td></tr>
    <tr><td>4</td><td>Buen gobierno corporativo</td><td>Lista de ítems con flechas (acordeón)</td><td>Blanco</td></tr>
    <tr><td>5</td><td>Marco Regulatorio</td><td>2 col: texto izquierda / collage de imágenes derecha</td><td>Blanco/oscuro</td></tr>
    <tr><td>—</td><td>Pie de página</td><td>Estándar</td><td>Carbón oscuro</td></tr>
  </tbody>
</table>

<h3>Alineación de Contenido</h3>
<ul>
  <li><span class="ok">✅</span> «Responsabilidad social y buen gobierno corporativo» — coincide con el PDF</li>
  <li><span class="ok">✅</span> Subsección «Compromiso Integral ESG y Fortalecimiento Social» visible con 3 fotos de actividades sociales</li>
  <li><span class="ok">✅</span> 4 logos de ONGs: Alimenta la Solidaridad, Cámara de Comercio de Caracas, Fe y Alegría, ACIDE — el PDF instruye explícitamente mantenerlos intactos como validadores de reputación</li>
  <li><span class="ok">✅</span> Tres pilares de gobernanza visibles: Prevención AML, Estándar KYC, Código de Ética — coincide con el PDF</li>
  <li><span class="ok">✅</span> «Marco Regulatorio y Cumplimiento Legal» con collage de imágenes regulatorias — apropiado para el contexto</li>
</ul>

<!-- ── Resumen Fase 2 ── -->
<h2>Resumen de Ítems Marcados — Fase 2</h2>
<table>
  <thead><tr><th>#</th><th>Página</th><th>Severidad</th><th>Problema</th></tr></thead>
  <tbody>
    <tr class="summary-must"><td>1</td><td>Registro</td><td><span class="err">❌ Corregir</span></td><td>Sigla «SNV» debe corregirse a «SUNAVAL»</td></tr>
    <tr class="summary-warn"><td>2</td><td>Inicio</td><td><span class="warn">⚠️ Verificar</span></td><td>Confirmar si «Navegamos la Complejidad.» aparece como primera línea del titular hero</td></tr>
    <tr class="summary-warn"><td>3</td><td>Contacto</td><td><span class="warn">⚠️ Verificar</span></td><td>Titular hero puede estar faltando la palabra «corporativa» al final</td></tr>
    <tr class="summary-warn"><td>4</td><td>Contacto</td><td><span class="warn">⚠️ Confirmar</span></td><td>Campo del formulario «Nombre y Apellido» vs. brief que especifica «Nombre»</td></tr>
    <tr class="summary-warn"><td>5</td><td>Contacto</td><td><span class="warn">⚠️ Confirmar</span></td><td>Número de fax listado — verificar si está vigente con el cliente</td></tr>
    <tr class="summary-warn"><td>6</td><td>Empresa</td><td><span class="warn">⚠️ Verificar</span></td><td>Confirmar que los 7 socios estratégicos aparecen en la grilla de logos</td></tr>
    <tr class="summary-warn"><td>7</td><td>Empresa</td><td><span class="warn">⚠️ Verificar</span></td><td>Confirmar que los roles del equipo directivo aparecen en el texto de las tarjetas</td></tr>
    <tr class="summary-warn"><td>8</td><td>Servicios</td><td><span class="warn">⚠️ Verificar</span></td><td>Confirmar que las tarjetas muestran la versión larga de descripción (no el texto abreviado de Inicio)</td></tr>
    <tr class="summary-warn"><td>9</td><td>Registro-PJ</td><td><span class="warn">⚠️ Confirmar</span></td><td>«Planilla de ATD» — verificar nombre del formulario con el cliente</td></tr>
    <tr class="summary-warn"><td>10</td><td>Registro-PJ</td><td><span class="warn">⚠️ Confirmar</span></td><td>Sección «Requisitos» adicional (no en PN) — confirmar asimetría intencional</td></tr>
    <tr class="summary-ph"><td>11</td><td>Blog</td><td><span class="ph">🔲 Pendiente</span></td><td>8/9 tarjetas de artículos son Lorem ipsum — reemplazar antes del lanzamiento</td></tr>
    <tr class="summary-ph"><td>12</td><td>Blog-detalle</td><td><span class="ph">🔲 Pendiente</span></td><td>Cuerpo completo del artículo es marcador de posición — reemplazar antes del lanzamiento</td></tr>
  </tbody>
</table>


<!-- ════════════════════════════════════════════════════════════
     FASE 3 — AUDITORÍA DE CONSISTENCIA
     ════════════════════════════════════════════════════════════ -->
<div class="phase-break"></div>
<h1>III. Fase 3 – Auditoría de Consistencia entre Páginas</h1>

<div class="meta-box">
  <p><strong>Fecha de revisión:</strong> 26 de febrero de 2026</p>
  <p>Esta auditoría compara las 10 páginas entre sí para detectar inconsistencias visuales y estructurales. Los ítems se clasifican como: <span class="ok">✅ Consistente</span> — mismo tratamiento en todas las páginas aplicables; <span class="warn">⚠️ Variación</span> — difiere entre páginas, puede ser intencional o requerir alineación; <span class="err">❌ Inconsistencia</span> — diferencia inequívoca que debe resolverse antes de la implementación.</p>
</div>

<h2>1. Navegación</h2>
<table>
  <thead><tr><th>Elemento</th><th>Observación</th><th>Estado</th></tr></thead>
  <tbody>
    <tr><td>Estructura del menú</td><td>Idéntica en las 10 páginas: Logo + 4 enlaces + acciones de auth</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Estado activo del menú</td><td>La página correcta resaltada en verde en páginas que están en el menú</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Páginas de Registro (3)</td><td>Ningún ítem resaltado — correcto, Registro no está en el menú</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Responsabilidad Social</td><td>Ningún ítem resaltado — correcto, accesible desde el pie de página</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Fondo del menú</td><td>Blanco, consistente en todas las páginas</td><td><span class="ok">✅</span></td></tr>
  </tbody>
</table>

<h2>2. Pie de Página</h2>
<table>
  <thead><tr><th>Elemento</th><th>Observación</th><th>Estado</th></tr></thead>
  <tbody>
    <tr><td>Estructura</td><td>Idéntica: 3 columnas de enlaces + barra de contacto + copyright</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Fondo</td><td>Carbón oscuro — consistente en las 10 páginas</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Crédito «Diseñado por Novanet»</td><td>Visible en todas las páginas</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Enlances del pie</td><td>Aparentemente consistentes; Responsabilidad Social aparece como enlace</td><td><span class="ok">✅</span></td></tr>
  </tbody>
</table>

<h2>3. Patrón de Sección Hero</h2>
<table>
  <thead><tr><th>Elemento</th><th>Observación</th><th>Estado</th></tr></thead>
  <tbody>
    <tr><td>Diseño</td><td>2 col (texto izquierda / escultura derecha) consistente en páginas 1–7 y 10</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Blog-detalle</td><td>Se aparta del patrón — usa foto editorial completa. Intencional para contexto de artículo.</td><td><span class="warn">⚠️ Intencional</span></td></tr>
    <tr><td>Registro sub-páginas (PN, PJ)</td><td>Se apartan del patrón — usan pill de etiqueta + tarjetas de pasos. Intencional para flujo de formulario.</td><td><span class="warn">⚠️ Intencional</span></td></tr>
    <tr><td>Fondo del hero</td><td>Blanco en todas las páginas aplicables</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Presencia de CTA</td><td>Todas las secciones hero tienen botón CTA, excepto Blog-detalle (página de contenido)</td><td><span class="ok">✅</span></td></tr>
  </tbody>
</table>

<h2>4. Uso de Esculturas 3D Doradas</h2>
<table>
  <thead><tr><th>Elemento</th><th>Observación</th><th>Estado</th></tr></thead>
  <tbody>
    <tr><td>Una escultura por página</td><td>Cada página principal tiene una escultura distinta — sin repeticiones entre páginas de marketing</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Doble función planta + edificios</td><td>Usados tanto como acentos hero como íconos de selección (Inicio, Servicios, Registro)</td><td><span class="ok">✅ Intencional</span></td></tr>
    <tr><td>Posición de la escultura</td><td>Siempre a la derecha del texto hero</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Esculturas sobre fondo oscuro</td><td>No se usan en secciones verde oscuro — solo aparecen en heroes blancos</td><td><span class="ok">✅</span></td></tr>
  </tbody>
</table>

<h2>5. Estilo de Botón CTA</h2>
<table>
  <thead><tr><th>Elemento</th><th>Observación</th><th>Estado</th></tr></thead>
  <tbody>
    <tr><td>Color de fondo</td><td>Verde oscuro — consistente</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Color del texto</td><td>Blanco — consistente</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Ícono</td><td>Tilde (✓) en CTAs hero y primarios</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Variaciones de tamaño</td><td>Dos tamaños: hero (más grande) y a nivel de tarjeta (más pequeño) — apropiado</td><td><span class="ok">✅ Intencional</span></td></tr>
    <tr><td>Botón secundario/fantasma</td><td>No observado en ninguna maqueta — confirmar si existe variante secundaria</td><td><span class="warn">⚠️ Verificar</span></td></tr>
  </tbody>
</table>

<h2>6. Secciones Destacadas Verde Oscuro</h2>
<table>
  <thead><tr><th>Página</th><th>Contenido</th><th>Estado</th></tr></thead>
  <tbody>
    <tr><td>Inicio</td><td>3 tarjetas de servicio (foto + título + descripción)</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Empresa</td><td>Texto del enunciado fundacional (centrado) + grilla de íconos de valores</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Servicios</td><td>3 tarjetas de servicio (mismo patrón que Inicio)</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Blog</td><td>Banner de etiqueta «Todos los artículos» únicamente</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Contacto</td><td>Sección del formulario usa fondo de foto oscura, no el verde plano de marca</td><td><span class="warn">⚠️ Variación — confirmar con diseñador</span></td></tr>
    <tr><td>Registro-PN / PJ</td><td>Sección del formulario de múltiples pasos</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Responsabilidad-social</td><td>Sección RSC con fotos de actividades sociales</td><td><span class="ok">✅</span></td></tr>
  </tbody>
</table>

<h2>7. Tarjetas de Servicio (Presentes en Inicio y Servicios)</h2>
<table>
  <thead><tr><th>Elemento</th><th>Inicio</th><th>Servicios</th><th>Estado</th></tr></thead>
  <tbody>
    <tr><td>Orden de tarjetas</td><td>Intermediación → Finanzas → Estructuración</td><td>Intermediación → Finanzas → Estructuración</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Fotos de tarjetas</td><td>Presentes</td><td>Presentes</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Longitud de descripción</td><td>Aparentemente más corta (teaser)</td><td>Aparentemente más larga (descripción completa)</td><td><span class="warn">⚠️ Variación intencional — verificar en Figma</span></td></tr>
  </tbody>
</table>

<h2>8. Patrón de Selector Persona Natural / Persona Jurídica</h2>
<table>
  <thead><tr><th>Página</th><th>Contexto</th><th>Texto del CTA</th><th>Estado</th></tr></thead>
  <tbody>
    <tr><td>Inicio</td><td>Informativo — muestra perfiles de usuario</td><td>Solo etiqueta (Persona natural / Persona jurídica)</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Servicios</td><td>Acción — inicia el registro</td><td>«Quiero registrarme ✓» (2 botones separados)</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Registro</td><td>Decisión — selecciona el tipo</td><td>«Selecciona una opción para comenzar» (tarjeta = CTA)</td><td><span class="ok">✅</span></td></tr>
  </tbody>
</table>
<p>El patrón escala apropiadamente de informativo → acción → decisión. Visualmente consistente en todo el sitio.</p>

<h2>9. Pills de Etiqueta de Página (Flujo de Registro)</h2>
<table>
  <thead><tr><th>Elemento</th><th>Persona Natural</th><th>Persona Jurídica</th><th>Estado</th></tr></thead>
  <tbody>
    <tr><td>Color del pill</td><td>Verde</td><td>Verde</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Texto del pill</td><td>«Persona Natural»</td><td>«Persona Jurídica»</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Posición</td><td>Parte superior de la página, sobre los pasos</td><td>Parte superior de la página, sobre los pasos</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Subtítulo de página</td><td>Presente</td><td>Presente</td><td><span class="ok">✅</span></td></tr>
  </tbody>
</table>

<h2>10. Tarjetas de Pasos y Formulario (Flujo de Registro)</h2>
<table>
  <thead><tr><th>Elemento</th><th>Persona Natural</th><th>Persona Jurídica</th><th>Estado</th></tr></thead>
  <tbody>
    <tr><td>Número de pasos</td><td>3</td><td>3</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Diseño de tarjeta de paso</td><td>Insignia numerada + foto</td><td>Insignia numerada + foto</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Nombre del Paso 1</td><td>Planilla de la CVV</td><td>Planilla de ATD</td><td><span class="warn">⚠️ Diferencia esperada — confirmar nombres</span></td></tr>
    <tr><td>Nombre del Paso 2</td><td>Registro en línea</td><td>Registro en línea</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Nombre del Paso 3</td><td>Envío de recaudos</td><td>Envío de recaudos</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Pestañas del formulario</td><td>~8 pestañas numeradas</td><td>~8 pestañas numeradas</td><td><span class="ok">✅</span></td></tr>
    <tr><td>Encabezado del formulario</td><td>Aceptación contrato para el Inversor (PN)</td><td>Aceptación contrato para Persona Jurídica (PJ)</td><td><span class="ok">✅ Correctamente diferenciado</span></td></tr>
    <tr><td>Fondo del formulario</td><td>Oscuro</td><td>Oscuro</td><td><span class="ok">✅</span></td></tr>
  </tbody>
</table>

<h2>11. Asimetrías Estructurales (Por Diseño — Preservar)</h2>
<p>Estas diferencias entre páginas son intencionalmente asimétricas y deben mantenerse tal como están en la implementación:</p>
<table>
  <thead><tr><th>Ítem</th><th>Descripción</th></tr></thead>
  <tbody>
    <tr><td>Extensión de la página Empresa</td><td>Significativamente más larga (7 secciones vs. promedio de 3–4). Apropiada dado el volumen de información corporativa.</td></tr>
    <tr><td>Hero de Blog-detalle</td><td>Usa foto editorial en lugar de escultura. Correcto para el contexto de artículo.</td></tr>
    <tr><td>Sub-páginas de Registro (PN, PJ)</td><td>Omiten el patrón hero + escultura. Correcto para un flujo de formulario enfocado.</td></tr>
    <tr><td>Sección «Requisitos» de PJ</td><td>Sección adicional no presente en PN. Apropiada — PJ tiene documentación más compleja.</td></tr>
    <tr><td>Fondo del formulario de Contacto</td><td>Usa foto oscura en lugar de verde plano. Distinción visual apropiada para el formulario.</td></tr>
    <tr><td>Responsabilidad Social en navegación</td><td>No aparece en el menú principal — solo accesible desde el pie de página. Correcto según arquitectura de información.</td></tr>
  </tbody>
</table>

<h2>Resumen Final: Ítems que Requieren Resolución Antes de la Implementación</h2>

<h3>Debe Corregirse (❌)</h3>
<table>
  <thead><tr><th>#</th><th>Problema</th><th>Página</th><th>Acción</th></tr></thead>
  <tbody>
    <tr class="summary-must"><td>1</td><td>«SNV» debe corregirse a «SUNAVAL»</td><td>Registro</td><td>Corregir en Figma y propagar a la implementación</td></tr>
  </tbody>
</table>

<h3>Requiere Verificación en el Archivo Figma Fuente (⚠️)</h3>
<table>
  <thead><tr><th>#</th><th>Problema</th><th>Página</th><th>Acción</th></tr></thead>
  <tbody>
    <tr><td>2</td><td>Confirmar que «Navegamos la Complejidad.» aparece como primera línea del titular hero</td><td>Inicio</td><td>Abrir Figma, verificar capa de texto</td></tr>
    <tr><td>3</td><td>Confirmar que «corporativa» aparece al final del titular hero</td><td>Contacto</td><td>Abrir Figma, verificar capa de texto</td></tr>
    <tr><td>4</td><td>Confirmar etiqueta «Nombre y Apellido» vs. «Nombre» del brief</td><td>Contacto</td><td>Confirmar con el documento de contenido</td></tr>
    <tr><td>5</td><td>Confirmar que los 7 logos de socios estratégicos están presentes en la grilla</td><td>Empresa</td><td>Abrir Figma, contar ítems de logos</td></tr>
    <tr><td>6</td><td>Confirmar que los roles del equipo directivo aparecen en las tarjetas</td><td>Empresa</td><td>Abrir Figma, inspeccionar texto de tarjetas</td></tr>
    <tr><td>7</td><td>Confirmar que las tarjetas de servicio muestran la versión larga en Servicios</td><td>Servicios vs. Inicio</td><td>Abrir Figma, comparar capas de texto</td></tr>
    <tr><td>8</td><td>Confirmar «Planilla de ATD» como nombre correcto del formulario</td><td>Registro-PJ</td><td>Confirmar con el cliente</td></tr>
    <tr><td>9</td><td>Fax — verificar si el número está vigente</td><td>Contacto</td><td>Confirmar con el cliente</td></tr>
    <tr><td>10</td><td>Confirmar que el fondo de foto oscura en el formulario de Contacto es intencional</td><td>Contacto</td><td>Verificar con el diseñador</td></tr>
  </tbody>
</table>

<h3>Contenido de Marcador de Posición — Reemplazar antes del Lanzamiento (🔲)</h3>
<table>
  <thead><tr><th>#</th><th>Ítem</th><th>Página</th></tr></thead>
  <tbody>
    <tr><td>11</td><td>8/9 tarjetas de artículos del blog (Lorem ipsum)</td><td>Blog</td></tr>
    <tr><td>12</td><td>Cuerpo completo del artículo de muestra</td><td>Blog-detalle</td></tr>
  </tbody>
</table>

</body>
</html>
"""

# ---------------------------------------------------------------------------
# Generate PDF
# ---------------------------------------------------------------------------
output_path = f'{BASE}/docs/design-review/Revision-Diseno-Web-Maximiza.pdf'
os.makedirs(os.path.dirname(output_path), exist_ok=True)

print("Generando PDF...")
html = HTML(string=HTML_CONTENT, base_url=BASE)
html.write_pdf(
    output_path,
    stylesheets=[CSS(string=CSS_STYLE)],
    presentational_hints=True,
)
print(f"PDF generado: {output_path}")
