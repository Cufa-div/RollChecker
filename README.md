# RollChecker

Analizador de piezas (gear) de **Epic Seven**: dice de un vistazo si una pieza sirve, es dudosa o no sirve, qué héroes la aprovecharían y si vale la pena seguir mejorándola.

> Proyecto de fans, sin afiliación con Smilegate ni con Epic Seven. Open-source, sin fines de lucro. Todo corre en tu navegador; **la app no guarda tus piezas ni envía nada a ningún servidor**.

## Cómo usarlo
Abrí `index.html` en el navegador (doble clic, sin instalar nada) o usá la versión publicada en GitHub Pages.

- **Analizar**: subí una captura de la pantalla «Mejorar armamento» (o completá la pieza a mano). La lectura es por OCR ([Tesseract.js](https://github.com/naptha/tesseract.js), se carga desde un CDN, por lo que hace falta conexión).
- **En vivo**: compartí la pantalla del juego y la app lee la pieza cada vez que cambia.

## Qué hace
- **Score** con los coeficientes de Fribbels (un roll máximo = 8 puntos; Velocidad ×2, Prob. crítico ×1.6, Daño crítico ×8/7).
- Semáforo **Sirve / Dudosa / No sirve**, tabla de encaje por rol y consejos (modificar, reforjar, seguir mejorando, set).
- **Héroes que la usarían**: 142 héroes (tiers SS, S y A) con el promedio de sus builds reales.
- **¿Vale la pena seguir mejorando?**: simulación Monte Carlo de la probabilidad de terminar en «Sirve» en +15. Es una estimación propia (supone igual probabilidad para todas las substats), no un dato del juego.
- Los umbrales del semáforo y de la proyección son una **propuesta** del autor; se pueden cambiar en `UMBRALES` y `PROYECCION` dentro de `index.html`.

## Mejora masiva (no incluida en esta versión)
La lectura de las 16 piezas de la pantalla «Mejora masiva» necesita plantillas con los íconos del juego (arte de Smilegate), que **no se redistribuyen** aquí. Sin ese archivo (`datos-iconos.js`) la función queda desactivada y el resto de la app funciona igual.

## Datos y créditos
- Fórmulas del Score y coeficientes: [Fribbels Epic 7 Optimizer](https://github.com/fribbels/Fribbels-Epic-7-Optimizer).
- Stats promedio y sets de los héroes: [epic7db.com](https://epic7db.com), que copia el Hero Library de Fribbels (datos del 13/12/2026). Se regeneran con `python datos/generar_heroes.py` a partir de `datos/heroes_epic7db.txt`; los tiers salen de `datos/tierA_pvp.txt` y `datos/tierA_pve.txt` más las listas SS/S del propio script.
- Reglas de sets, modificación y reforja: ver `investigacion/sets_y_modificacion.md` (con fuentes).
- Epic Seven y todo su contenido pertenecen a Smilegate.

## Licencia
[MIT](LICENSE).
