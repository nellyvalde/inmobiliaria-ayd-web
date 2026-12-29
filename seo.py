"""SEO local: datos del negocio, metadatos, datos estructurados, páginas por tipo, sitemap y robots."""
import html
import json

BASE = 'https://inmobiliariaayd.online'

NEGOCIO = {
    'nombre': 'Inmobiliaria A&D',
    'telefonos': ['+573023487290', '+573016484500', '+573222559802'],
    'correo': 'inmobiliariaayd5@gmail.com',
    'calle': 'Calle 7 # 7-42, C.C. San Andresito, Local 12',
    'ciudad': 'Fusagasugá',
    'departamento': 'Cundinamarca',
    # Tomadas de la ficha del negocio en Google Maps (2026-12-29).
    'coordenadas': (4.343591, -74.362709),
    # PENDIENTE: enlaces del perfil de Google y de redes, para "sameAs". Ejemplo: ['https://facebook.com/...']
    'perfiles': [],
}

ZONAS = ['Fusagasugá', 'Silvania', 'San Bernardo', 'Ricaurte', 'Girardot', 'El Carmen de Apicalá']

INICIO_TITULO = 'Inmobiliaria en Fusagasugá | Casas, lotes y arriendos – A&D'
INICIO_DESC = ('Inmobiliaria en Fusagasugá, Cundinamarca, con 8 años de experiencia. Venta de casas, apartamentos y '
               'lotes, y arriendos. C.C. San Andresito, local 12.')

# Páginas por tipo de inmueble. Cada una toma los inmuebles de data/inmuebles.json según "categorias".
PAGINAS = [
    {'slug': 'casas-en-venta-fusagasuga', 'menu': 'Casas en venta', 'categorias': ['casa'], 'negocio': 'Venta',
     'titulo': 'Casas en venta en Fusagasugá y alrededores | Inmobiliaria A&D',
     'h1': 'Casas en venta en Fusagasugá y alrededores',
     'desc': 'Casas en venta cerca de Fusagasugá y en la región. Fotos, precios y visita con Inmobiliaria A&D, en el C.C. San Andresito, local 12.',
     'intro': ['Aquí están las casas que tenemos disponibles hoy. Cada ficha dice en qué municipio queda, su área y su precio.',
               'Si buscas casa en un barrio específico de Fusagasugá y no la ves publicada, cuéntanos tu presupuesto y la zona: te avisamos cuando tengamos una que encaje.']},
    {'slug': 'apartamentos-en-venta-fusagasuga', 'menu': 'Apartamentos', 'categorias': ['apartamento'], 'negocio': 'Venta',
     'titulo': 'Apartamentos en venta en Fusagasugá | Inmobiliaria A&D',
     'h1': 'Apartamentos en venta en Fusagasugá y la región',
     'desc': 'Apartamentos en venta en Pamplonita, Fusagasugá, y proyectos en Ricaurte y El Carmen de Apicalá. Precios y fotos.',
     'intro': ['En Fusagasugá tenemos apartaestudios y apartamentos en Torres de Pamplonita. También ofrecemos proyectos en Ricaurte y El Carmen de Apicalá.',
               'Te ayudamos a revisar las opciones de pago y el acompañamiento para tu crédito.']},
    {'slug': 'lotes-en-venta-fusagasuga', 'menu': 'Lotes', 'categorias': ['lote', 'proyecto'], 'negocio': 'Venta',
     'titulo': 'Lotes en venta en Fusagasugá y alrededores | Inmobiliaria A&D',
     'h1': 'Lotes y proyectos campestres en Fusagasugá y alrededores',
     'desc': 'Lotes en venta en Fusagasugá, Silvania, San Bernardo y El Carmen de Apicalá. Lotes urbanos y campestres con precios y fotos.',
     'intro': ['Lotes urbanos y campestres en Fusagasugá (Mandalay, Villamayorga), Silvania, San Bernardo y El Carmen de Apicalá.',
               'Antes de separar un lote te explicamos los documentos, los servicios disponibles y la forma de pago de cada uno. Si vas a construir, te acompañamos con el trámite de la licencia.']},
    {'slug': 'arriendos-fusagasuga', 'menu': 'Arriendos', 'categorias': ['arriendo'], 'negocio': 'Arriendo',
     'titulo': 'Arriendos en Fusagasugá | Inmobiliaria A&D',
     'h1': 'Arriendos en Fusagasugá',
     'desc': '¿Buscas arriendo en Fusagasugá o quieres arrendar tu casa, apartamento o local? Inmobiliaria A&D te acompaña.',
     'intro': ['Si buscas casa, apartamento o local en arriendo en Fusagasugá, escríbenos con la zona, el valor mensual que puedes pagar y cuántas personas van a vivir: te contamos qué hay disponible.',
               'Si eres propietario, nos encargamos de publicar tu inmueble, mostrarlo y acompañarte con el contrato.']},
]


def e(t):
    return html.escape(str(t), quote=True)


def negocio_ld():
    n = NEGOCIO
    d = {
        '@context': 'https://schema.org', '@type': 'RealEstateAgent', '@id': BASE + '/#negocio',
        'name': n['nombre'], 'url': BASE + '/', 'image': BASE + '/og.png', 'logo': BASE + '/logo.svg',
        'telephone': n['telefonos'][0], 'email': n['correo'],
        'contactPoint': [{'@type': 'ContactPoint', 'telephone': t, 'contactType': 'customer service', 'availableLanguage': 'es'} for t in n['telefonos']],
        'address': {'@type': 'PostalAddress', 'streetAddress': n['calle'], 'addressLocality': n['ciudad'],
                    'addressRegion': n['departamento'], 'addressCountry': 'CO'},
        'areaServed': [{'@type': 'City', 'name': z} for z in ZONAS],
        'openingHoursSpecification': [
            {'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'], 'opens': '08:00', 'closes': '18:00'},
            {'@type': 'OpeningHoursSpecification', 'dayOfWeek': 'Saturday', 'opens': '08:00', 'closes': '13:00'}],
    }
    if n['coordenadas']:
        d['geo'] = {'@type': 'GeoCoordinates', 'latitude': n['coordenadas'][0], 'longitude': n['coordenadas'][1]}
    if n['perfiles']:
        d['sameAs'] = n['perfiles']
    return d


def migas(*pasos):
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': k + 1, 'name': nom, 'item': BASE + ruta} for k, (nom, ruta) in enumerate(pasos)]}


def cabeza(titulo, desc, ruta, imagen='og.png', ld=()):
    url = BASE + ruta
    medidas = ('<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
               if imagen == 'og.png' else '')
    bloques = ''.join('<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + '</script>\n' for d in ld)
    return f"""<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{e(NEGOCIO['nombre'])}">
<meta property="og:locale" content="es_CO">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{BASE}/{imagen}">
{medidas}<meta name="twitter:card" content="summary_large_image">
{bloques}""".rstrip('\n')


def sitemap(rutas):
    urls = ''.join(f'  <url><loc>{BASE}{r}</loc></url>\n' for r in rutas)
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n'


ROBOTS = f'User-agent: *\nAllow: /\nDisallow: /admin/\n\nSitemap: {BASE}/sitemap.xml\n'
