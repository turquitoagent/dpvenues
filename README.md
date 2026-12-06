# Dale Play Venues · Presentación v3

Sitio de una sola página con Rosario Arena, Córdoba Arena, Music Hall y Teatro Ópera.

## Estructura

```
docs/            Sitio listo para publicar (abrir docs/index.html)
  index.html
  fotos/         Renders, fotos y planos de configuración
  planos/        Plantas de arquitectura (botón "Explorar planos")
src/             Código fuente que genera docs/index.html
  gen.py         Contenido de las slides (textos ES/EN, fotos, carruseles)
  shell.html     Estilos y JavaScript (navegación, carruseles, visor de planos)
  cfg.js         Configuraciones de campo y capacidades por venue
  mapjs.js       Mapa regional
  cmap.js        Mapa de Corrientes
```

## Ver en local

Abrí `docs/index.html` en el navegador. No necesita instalar nada.

## Editar y regenerar

1. Cambiá textos en `src/gen.py` o capacidades en `src/cfg.js`.
2. Corré `python3 src/gen.py` (Python 3, sin dependencias).
3. Se reescribe `docs/index.html`.

## Publicar con GitHub Pages

1. Subí esta carpeta a un repositorio.
2. En GitHub: Settings → Pages → Source: "Deploy from a branch", rama `main`, carpeta `/docs`.
3. El sitio queda en `https://<usuario>.github.io/<repositorio>/`.

Si el repositorio es público, cualquiera con el link puede ver el sitio y las imágenes.
