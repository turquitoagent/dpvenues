# Genera el sitio v2 (presentación de venta) a partir de datos.
import html, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
E = html.escape

def bi(es, en): return '<span class="es">%s</span><span class="en">%s</span>' % (es, en)
def ph(k, alt='', cls='', move=''):
    return '<figure class="ph %s%s" data-zoom><img src="fotos/%s.jpg" alt="%s" loading="lazy"></figure>' % (cls, (' move ' + move) if move else '', k, E(alt))
def bullets(items):
    out = '<ul class="bl">'
    for it in items:
        es, en = it[0], it[1]; more = len(it) > 2 and it[2]
        out += '<li class="rv%s">%s</li>' % (' more' if more else '', bi(es, en))
    return out + '</ul>'

S = []  # slides
def slide(html_, cls='', sid=''):
    S.append('<section class="slide %s"%s>%s</section>' % (cls, (' id="%s"' % sid) if sid else '', html_))

def eyebrow(es, en): return '<div class="eyebrow mono rv">%s</div>' % bi(es, en)
def h2(es, en, cls=''): return '<h2 class="h2 rv %s">%s</h2>' % (cls, bi(es, en))
def lead(es, en, more=False): return '<p class="lead rv%s">%s</p>' % (' more' if more else '', bi(es, en))
def chips(items): return '<div class="chips rv">' + ''.join(('<span><small>%s</small><b>%s</b></span>' % (bi(it[0], it[1]), bi(it[2], it[3]))) if len(it) == 4 else '<span><b>%s</b></span>' % bi(it[0], it[1]) for it in items) + '</div>'

# ---------- 1 Portada
slide('''<div class="hero-bg">
 <figure class="ph move slide-img s1"><img src="fotos/r-ext3.jpg" alt="Rosario Arena"></figure>
 <figure class="ph move m2 slide-img s2"><img src="fotos/c-r2.jpg" alt="Córdoba Arena"></figure>
 <figure class="ph move m3 slide-img s3"><img src="fotos/m-fdia.jpg" alt="Music Hall"></figure></div>
 <div class="wrap hero-in">''' + eyebrow('DP Venues', 'DP Venues') +
 '<h1 class="rv">' + bi('La nueva ruta del entretenimiento en vivo en Argentina', 'The new route for live entertainment in Argentina') + '</h1>' +
 '<div class="names rv"><a href="#rosario">Rosario Arena</a><a href="#cordoba">Córdoba Arena</a><a href="#palermo">Music Hall</a></div></div>', 'cover')

# ---------- 2 Snapshot
rows = [('Capacidad', 'Capacity', ['10.664', '12.055', '3.300'], ['10,664', '12,055', '3,300']),
        ('Palcos VIP', 'VIP boxes', ['26', '36', '30'], None),
        ('Lounges VIP', 'VIP lounges', ['1', '2', '3'], None),
        ('Espectadores por año', 'Fans per year', ['550 K', '900 K', '350 K'], ['550K', '900K', '350K']),
        ('Apertura', 'Opening', ['Oct 2027', '4Q 2028', '4Q 2028'], None)]
heads = [('r-ext3', 'Rosario', 'Rosario Arena'), ('c-r1', 'Córdoba', 'Córdoba Arena'), ('m-fnoche', 'Buenos Aires', 'Music Hall')]
t = '<div class="vt rv"><div class="corner"></div>' + ''.join('<div class="hd"><figure class="ph"><img src="fotos/%s.jpg" alt="%s" loading="lazy"></figure><span><small>%s</small>%s</span></div>' % (k, n, c, n) for k, c, n in heads)
for es, en, v, ven in rows:
    t += '<div class="lab">%s</div>' % bi(es, en) + ''.join('<div class="val">%s</div>' % (bi(x, ven[i]) if ven else x) for i, x in enumerate(v))
t += '</div>'
slide('<div class="wrap">' + eyebrow('Snapshot', 'Snapshot') + h2('Los Venues', 'The Venues') + t +
'</div>', 'snap')

# ---------- 3 La oportunidad
slide('<div class="split"><div class="txt">' + eyebrow('La oportunidad', 'The opportunity') +
      h2('Estamos construyendo una red de venues en las ciudades más importantes del país', 'We are building a venue network in the country’s most important cities') +
      bullets([('En el interior de Argentina no existen recintos indoor de escala internacional. Para ver un show, el público tiene que viajar a Buenos Aires.', 'There are no international-scale indoor venues in Argentina’s interior. To see a show, fans have to travel to Buenos Aires.'),
               ('Existen más de <b>6 millones de personas</b> a menos de 200 km de <b>Córdoba y Rosario</b>: ciudades que fueron focos culturales durante años y que hoy no tienen el espacio necesario para recibir un show internacional.', 'More than <b>6 million people</b> live within 200 km of <b>Córdoba and Rosario</b>: cities that were cultural hubs for years and today lack a space able to host an international show.'),
               ('Es por eso que estamos construyendo los venues para recibir los principales shows del país y reactivar las ciudades del interior: <b>más shows, más turismo, más cultura</b>.', 'That is why we are building the venues to host the country’s biggest shows and revive the cities of the interior: <b>more shows, more tourism, more culture</b>.')]) +
      '</div>' + ph('c-bowl', 'Público en Córdoba Arena', 'big', 'm2') + '</div>')

# ---------- 5 Arena urbana
slide(ph('c-r4', 'Córdoba Arena en la ciudad', 'bg', 'm3') + '<div class="wrap over">' + eyebrow('El concepto', 'The concept') +
      h2('Centros de entretenimiento urbano', 'Urban entertainment centers') +
      lead('La infraestructura que el entretenimiento argentino necesita.', 'The infrastructure Argentine entertainment needs.') +
      bullets([('Estamos llevando los shows al corazón de las <b>principales ciudades del país</b>.', 'We are bringing shows to the heart of the <b>country’s main cities</b>.'),
               ('Hacemos foco en el <b>entretenimiento local e internacional</b> y la <b>logística eficiente</b>: a los arenas se llega en transporte público, a pie o en auto.', 'We focus on <b>local and international entertainment</b> and <b>efficient logistics</b>: the arenas are reachable by public transport, on foot or by car.'),
               ('Rodeada de áreas comerciales, gastronomía, universidades y vida urbana.', 'Surrounded by retail areas, restaurants, universities and city life.', 1),
               ('Se activa toda la zona <b>antes, durante y después</b> de cada show.', 'The whole area comes alive <b>before, during and after</b> every show.', 1)]) + '</div>', 'full')

OBRA = {'rosario': ['fotos/obra-ros-%d.jpg' % i for i in range(1, 10)]}
PLANOS = {
 'rosario': [['planos/ros-1','Planta 1 · Campo','Level 1 · Floor'],['planos/ros-2','Planta 2 · Explanada','Level 2 · Concourse'],['planos/ros-3','Planta 3 · Servicios','Level 3 · Services'],['planos/ros-4','Planta 4 · Palcos','Level 4 · Boxes'],['planos/ros-5','Planta 5 · Palcos y lounge','Level 5 · Boxes & lounge']],
 'cordoba': [['planos/cba-08','Subsuelo','Basement'],['planos/cba-01','Planta baja','Ground floor'],['planos/cba-02','Nivel 1 · Platea','Level 1 · Stands'],['planos/cba-03','Nivel 2 · Palcos','Level 2 · Boxes'],['planos/cba-04','Nivel 3 · Palcos y oficinas','Level 3 · Boxes & offices'],['planos/cba-05','Nivel 4','Level 4'],['planos/cba-06','Nivel 5','Level 5'],['planos/cba-07','Cubierta','Roof'],['planos/cba-09','Cortes','Sections'],['planos/cba-10','Vista 3D','3D view']],
 'palermo': [['planos/mh-1','2° subsuelo','Basement 2'],['planos/mh-2','1° subsuelo','Basement 1'],['planos/mh-3','Planta baja','Ground floor'],['planos/mh-4','1° piso','1st floor'],['planos/mh-5','2° piso','2nd floor'],['planos/mh-6','3° piso','3rd floor'],['planos/mh-7','Corte','Section']],
}

# ---------- venues
def venue(vid, name, sub, hero, intro_less, intro_more, ch, region, gal, plans, cfgline):
    slide(ph(hero, name, 'bg', 'm2') + '<div class="wrap over">' + '<div class="vnum mono rv">%s</div>' % E(sub) +
          '<h2 class="vname rv">%s<small>%s</small></h2>' % (name.split(' ')[0], ' '.join(name.split(' ')[1:])) + chips(ch) +
          lead(intro_less[0], intro_less[1]) + bullets(intro_more) + '</div>', 'full vhero', vid)
    if region:
        slide('<div class="wrap reg"><div class="txt">' + eyebrow('Impacto regional', 'Regional impact') +
              '<div class="big rv">%s</div><div class="mono dim rv">%s</div>' % (bi(region[0], region[1]), bi('personas a menos de 200 km', 'people within 200 km')) +
              lead(region[2], region[3]) + '</div><div class="map rv" data-region="%s"></div></div>' % region[4])
    g = '<div class="car rv"><button type="button" class="cbtn prev" aria-label="Anterior">‹</button><button type="button" class="cbtn next" aria-label="Siguiente">›</button><div class="track">' + ''.join('<figure class="cf" data-zoom><img src="fotos/%s.jpg" alt="%s" loading="lazy"><figcaption>%s</figcaption></figure>' % (k, E(a), bi(a, b)) for k, a, b in gal) + '</div></div>'
    slide('<div class="wrap">' + eyebrow('La experiencia', 'The experience') + h2(*cfgline[2]) + '</div>' + g, 'galslide carslide')
    pj = E(json.dumps([[k, a, b] for k, a, b in plans], ensure_ascii=False))
    slide('<div class="wrap">' + '<div class="cfg-head">' + '<div>' + eyebrow('Configuraciones de campo', 'Floor layouts') + h2(*cfgline[0]) + '</div>' +
          '<div class="tabs rv" role="tablist" data-v="%s"></div></div><div class="cfg-body rv" id="cfg-%s"></div>' % (vid, vid) +
          '<div class="xbtns"><button type="button" class="xplan rv" data-plans="%s" data-start="%d" data-name="%s">%s <span aria-hidden="true">↗</span></button>' % (E(json.dumps(PLANOS[vid], ensure_ascii=False)), {'rosario':0,'cordoba':1,'palermo':2}[vid], E(name), bi('Explorar planos', 'Explore floor plans')) +
          (('<button type="button" class="xplan rv" data-obra="%s">%s <span aria-hidden="true">↗</span></button>' % (E(json.dumps(OBRA[vid])), bi('Avance de obra', 'Construction progress'))) if vid in OBRA else '') + '</div></div>', 'cfgslide')

def tour(poster, name, url, lbl_es, lbl_en):
    slide(ph(poster, 'Recorrido virtual', 'bg', 'm3') + '<div class="wrap over">' + eyebrow(lbl_es, lbl_en) +
      h2('Recorré ' + name, 'Walk through ' + name) +
      lead('Un recorrido navegable por los espacios del venue.', 'A navigable walkthrough of the venue.') +
      '<a class="tour rv" href="%s" target="_blank" rel="noopener" data-tour data-name="%s">' % (E(url), E(name)) + bi('Abrir recorrido', 'Open tour') + ' <span aria-hidden="true">↗</span></a>' +
      '<p class="hint rv">' + bi('Arrastrá para mirar alrededor.', 'Drag to look around.') + '</p></div>', 'full')

venue('rosario', 'Rosario Arena', 'ROSARIO · PARQUE INDEPENDENCIA', 'r-ext3',
      ('Estamos construyendo un arena de <b>estándar internacional</b> para recibir los shows de mayor magnitud.', 'We are building an arena of <b>international standard</b> to host the biggest shows.'),
      [('<b>Inauguración octubre 2027</b>: la obra ya está al <b>50% de ejecución</b>.', '<b>Opening October 2027</b>: construction is already <b>50% complete</b>.'),
       ('Emplazado en el <b>predio de La Rural</b>, frente al Parque Independencia, con un <b>entorno gastronómico y de entretenimiento</b> los 365 días del año.', 'Set on the <b>La Rural grounds</b>, facing Parque Independencia, with a <b>dining and entertainment hub</b> 365 days a year.'),
       ('Más de <b>80 shows</b> y <b>550.000 espectadores</b> por año.', 'More than <b>80 shows</b> and <b>550,000 fans</b> a year.', 1),
       ('<b>Aeropuerto Internacional Rosario</b>, con frecuencias aéreas <b>nacionales e internacionales</b>.', '<b>Rosario International Airport</b>, with <b>domestic and international</b> flights.', 1),
       ('<b>Parking exclusivo</b>.', '<b>Exclusive parking</b>.', 1)],
      [('Inauguración', 'Opening', 'Oct 2027', 'Oct 2027'), ('Capacidad', 'Capacity', '10.664', '10,664'), ('Palcos VIP', 'VIP boxes', '26', '26'), ('Lounge VIP', 'VIP lounge', '1', '1')],
      ('+ 2,9 M', '+ 2.9 M', 'Rosario Arena pone en valor un espacio histórico, con impacto directo en toda la región: Gran Rosario, Santa Fe, Paraná, el norte de Buenos Aires y el sur de Santa Fe y Entre Ríos.',
       'Rosario Arena revives a historic site with a direct impact on the whole region: Greater Rosario, Santa Fe, Paraná, northern Buenos Aires and southern Santa Fe and Entre Ríos.', 'Rosario'),
      [('r-ext3', 'Vista exterior', 'Exterior'), ('ros-g1b', 'El arena de noche', 'The arena at night'), ('ros-g2', 'Vista desde el escenario', 'View from the stage'), ('ros-g3', 'Vista desde los palcos', 'View from the boxes'), ('ros-g4', 'Noche de show', 'Show night'), ('ros-g5', 'La sala completa', 'Full house'), ('ros-g6', 'Arena Lounge', 'Arena Lounge')],
      [('pl-ros-planta', 'Planta baja', 'Ground floor'), ('ros-plano-s1', 'Corte lateral', 'Side section')],
      [('Versatilidad y eficiencia en las configuraciones', 'Versatility and efficiency in every layout'),
       [('Cuatro configuraciones: de 3.800 a 10.664 personas.', 'Four layouts: from 3,800 to 10,664 people.'),
        ('La sala se adapta al tamaño de cada artista y suma fechas todo el año.', 'The arena adapts to each artist’s size and adds dates year-round.', 1)],
       ('Pensada para que cada show sea una experiencia única', 'Designed to make every show a unique experience'), 'ros-n3-escenario'])

tour('r-locales', 'Rosario Arena', 'https://kuula.co/share/LCHDT/collection/7dcCN?logo=-1&info=0&fs=1&vr=1&initload=0&thumbs=1', 'Recorrido 360°', '360° tour')

venue('cordoba', 'Córdoba Arena', 'CÓRDOBA · NUEVA CÓRDOBA', 'c-aerea',
      ('La primera ciudad del interior en actividad económica y cultural se prepara para recibir las grandes giras globales.', 'The leading city of Argentina’s interior in economic and cultural activity gets ready for the major global tours.'),
      [('Con un impacto directo en más de <b>3,3 millones de personas</b>, gran presencia de <b>universidades</b>, un <b>ecosistema corporativo</b> destacado y una ciudad que crece hacia <b>Nueva Córdoba</b>.', 'A direct impact on more than <b>3.3 million people</b>, a strong presence of <b>universities</b>, a solid <b>corporate ecosystem</b> and a city growing towards <b>Nueva Córdoba</b>.'),
       ('El venue se ubica en <b>Nueva Córdoba</b>, junto al <b>Distrito de las Artes</b>, el polo cultural y de mayor desarrollo de la ciudad.', 'The venue sits in <b>Nueva Córdoba</b>, next to the <b>Distrito de las Artes</b>, the city’s cultural and fastest-growing hub.', 1),
       ('Estamos realizando el primer <b>recinto indoor</b> de escala internacional de la ciudad.', 'We are building the city’s first international-scale <b>indoor venue</b>.', 1),
       ('Tendremos más de <b>100 shows</b> y <b>900.000 espectadores</b> al año.', 'We will host more than <b>100 shows</b> and <b>900,000 fans</b> a year.', 1),
       ('La ciudad posee el <b>Aeropuerto Internacional de Córdoba</b>, con frecuencias aéreas <b>nacionales e internacionales</b>.', 'The city has <b>Córdoba International Airport</b>, with <b>domestic and international</b> flights.', 1),
       ('<b>Parking exclusivo</b>.', '<b>Exclusive parking</b>.', 1)],
      [('Inauguración', 'Opening', '4Q 2028', 'Q4 2028'), ('Capacidad', 'Capacity', '12.055', '12,055'), ('Palcos VIP', 'VIP boxes', '36', '36'), ('Lounges VIP', 'VIP lounges', '2', '2')],
      ('+ 3,3 M', '+ 3.3 M', 'Córdoba Arena transforma Nueva Córdoba, el área con mayor potencial de la ciudad, con impacto directo en casi toda la provincia: Gran Córdoba, Punilla, Calamuchita y el corredor de la Ruta 9.',
       'Córdoba Arena transforms Nueva Córdoba, the city’s area with the greatest potential, with a direct impact on almost the whole province: Greater Córdoba, Punilla, Calamuchita and the Route 9 corridor.', 'Córdoba'),
      [('c-aerea', 'Vista aérea', 'Aerial view'), ('c-r2', 'Vista exterior', 'Exterior'), ('c-r1', 'Acceso principal', 'Main entrance'), ('c-bowl', 'Noche de show', 'Show night'), ('c-r3', 'En el corazón de la ciudad', 'In the heart of the city'), ('c-lounge', 'Lounge VIP', 'VIP lounge'), ('c-r4', 'Nueva Córdoba', 'Nueva Córdoba')],
      [('pl-cba-platea', 'Planta de platea', 'Seating level'), ('pl-cba-corte', 'Corte en perspectiva', 'Perspective section')],
      [('Versatilidad y eficiencia en las configuraciones', 'Versatility and efficiency in every layout'),
       [('Cuatro configuraciones: de 4.900 a 12.055 personas.', 'Four layouts: from 4,900 to 12,055 people.'),
        ('Los lounges laterales se suman en los formatos grandes.', 'Side lounges open up in the larger formats.', 1)],
       ('La arena', 'The arena'), 'cba-n-interior-v2'])

tour('c-lounge', 'Córdoba Arena', 'https://kuula.co/share/collection/7dMyP?logo=-1&info=0&fs=1&vr=1&initload=0&theme=000000ff&thumbs=1', 'Recorrido 360°', '360° tour')

venue('palermo', 'Music Hall', 'BUENOS AIRES · HIPÓDROMO DE PALERMO', 'm-fnoche',
      ('Un ícono arquitectónico que se transforma en un ícono cultural de la Ciudad de Buenos Aires.', 'An architectural icon becoming a cultural icon of the City of Buenos Aires.'),
      [('Se emplaza en el tradicional Hipódromo de Palermo, <b>sobre la primera línea de Av. del Libertador, en el corazón del barrio de Palermo</b>, <b>integrado con el desarrollo del nuevo Tattersall</b>.', 'Set in the traditional Palermo racecourse, <b>right on Avenida del Libertador, in the heart of Palermo</b>, <b>part of the new Tattersall development</b>.'),
       ('Arquitectura única y sustentable: una propuesta moderna en un edificio histórico de la Ciudad.', 'Unique, sustainable architecture: a modern venue inside a historic city building.', 1),
       ('<b>30 palcos corporativos</b> y <b>3 lounges</b> alrededor de una sala íntima.', '<b>30 corporate boxes</b> and <b>3 lounges</b> around an intimate room.', 1),
       ('Bares, restaurantes, terrazas y <b>parking exclusivo</b>, que funcionan más allá de los shows.', 'Bars, restaurants, terraces and <b>exclusive parking</b>, working beyond show nights.', 1),
       ('<b>350.000 tickets</b> por año.', '<b>350,000 tickets</b> a year.', 1)],
      [('Inauguración', 'Opening', '4Q 2028', 'Q4 2028'), ('Capacidad', 'Capacity', '3.300', '3,300'), ('Palcos VIP', 'VIP boxes', '30', '30'), ('Lounges VIP', 'VIP lounges', '3', '3')],
      None,
      [('m-fnoche', 'Fachada de noche', 'Facade at night'), ('m-fdia', 'Fachada sobre Libertador', 'Facade on Libertador'), ('m-hall', 'Galería comercial y acceso', 'Retail gallery and entrance'), ('m-bar', 'Bar y restaurante', 'Bar and restaurant'), ('m-sala1', 'La sala', 'The hall'), ('m-palco', 'Vista desde un palco', 'View from a box'), ('m-sala8', 'Acceso a la platea', 'Entrance to the stalls'), ('m-esc', 'La sala desde el escenario', 'The hall from the stage'), ('m-pasillo', 'Pasillo de palcos', 'Box corridor'), ('m-pbarra', 'Palco con barra', 'Box with bar')],
      [('pl-mh-planta', 'Planta baja', 'Ground floor'), ('pl-mh-corte', 'Corte', 'Section')],
      [('Una sala que se adapta a cada formato', 'A room that adapts to every format'),
       [('Show de pie o sentado, con el mismo nivel de experiencia.', 'Standing or seated shows, with the same level of experience.'),
        ('Espacios 100% configurables: conciertos, fiestas, cenas, foros y exposiciones.', '100% configurable spaces: concerts, parties, dinners, forums and exhibitions.', 1)],
       ('Pasión por los detalles', 'A passion for detail'), 'mh-p-platea'])

tour('m-sala8', 'Music Hall', 'https://craftexplore.com/VENUE/VENUE/', 'Recorrido 3D', '3D tour')

# ---------- Teatro Ópera
slide(ph('op-sala-show', 'Teatro Ópera', 'bg', 'm2') + '<div class="wrap over">' + '<div class="vnum mono rv">BUENOS AIRES · AV. CORRIENTES 860</div>' +
      '<h2 class="vname rv">Teatro<small>Ópera</small></h2>' +
      chips([('Capacidad', 'Capacity', '1.900', '1,900'), ('Historia', 'History', 'Desde 1872', 'Since 1872'), ('Estilo', 'Style', 'Art déco 1936', 'Art deco 1936'), ('Patrimonio', 'Heritage', 'Cultural de la Ciudad', 'City cultural heritage')]) +
      lead('Ponemos un pie en el corazón de la cultura del país.', 'We are stepping into the heart of the country’s culture.') +
      bullets([('<b>Inaugurado en 1872</b>, es una de las <b>salas más grandes</b> de la avenida de los teatros.', '<b>Opened in 1872</b>, it is one of the <b>largest halls</b> on the theatre avenue.'),
               ('<b>Patrimonio histórico y cultural</b> de la Ciudad de Buenos Aires.', '<b>Historic and cultural heritage</b> of the City of Buenos Aires.')]) + '</div>', 'full vhero', 'opera')
slide('<div class="wrap">' + eyebrow('Avenida Corrientes', 'Avenida Corrientes') + h2('El centro cultural de la ciudad que nunca duerme', 'The cultural heart of the city that never sleeps') +
      '<div class="cmap rv" id="cmap"></div></div>', 'cslide')
opg=[('op-fachada','Fachada art déco'),('op-foyer','Foyer'),('op-sala-lateral','La sala'),('op-pullman','Pullman y balcones'),('op-desde-escenario','Desde el escenario'),('op-sala-show','Platea')]
slide('<div class="car rv"><button type="button" class="cbtn prev" aria-label="Anterior">‹</button><button type="button" class="cbtn next" aria-label="Siguiente">›</button><div class="track">' + ''.join('<figure class="cf" data-zoom><img src="fotos/%s.jpg" alt="%s" loading="lazy"></figure>' % (k, E(a)) for k, a in opg) + '</div></div>', 'galslide carslide opcar')

# ---------- Cierre
slide(ph('r-campo', 'Show', 'bg', 'm3') + '<div class="wrap over end"><h2 class="thanks rv">' + bi('Gracias', 'Thank you') + '</h2></div>', 'full close')

body = '\n'.join(S)
tpl = open(os.path.join(HERE, 'shell.html'), encoding='utf-8').read()
out = tpl.replace('<!--SLIDES-->', body).replace('/*MAPJS*/', open(os.path.join(HERE, 'mapjs.js')).read()).replace('/*CMAPJS*/', open(os.path.join(HERE, 'cmap.js')).read()).replace('/*CFGJS*/', open(os.path.join(HERE, 'cfg.js')).read())
open(os.path.join(ROOT, 'docs', 'index.html'), 'w', encoding='utf-8').write(out)
print('slides', len(S))
