<div align="center">

# 💎 RollChecker

### ¿Esta pieza sirve o es basura? Descubrilo en un segundo.

Analizador de piezas (gear) de **Epic Seven**: te dice si una pieza **sirve, es dudosa o no sirve**, para **qué héroes** conviene y si **vale la pena seguir mejorándola**.

[![Probar la app](https://img.shields.io/badge/▶_Probar_la_app-gh--pages-F5C84C?style=for-the-badge)](https://cufa-div.github.io/RollChecker/)
[![Licencia MIT](https://img.shields.io/badge/licencia-MIT-6CC4F0?style=for-the-badge)](LICENSE)
[![Sin instalación](https://img.shields.io/badge/instalaci%C3%B3n-ninguna-8EDB6B?style=for-the-badge)](#-cómo-usarlo)

![HTML](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white)
![CSS](https://img.shields.io/badge/CSS3-1572B6?logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)
![Tesseract.js](https://img.shields.io/badge/OCR-Tesseract.js-4B8BBE)
![Privacidad](https://img.shields.io/badge/datos-100%25_en_tu_navegador-2EA043)

<img src="docs/veredicto.png" alt="RollChecker mostrando el veredicto «Sirve» de un collar de Velocidad, con sus stats, el encaje por rol y los héroes sugeridos" width="860">

</div>

> **Proyecto de fans**, sin afiliación con Smilegate ni con Epic Seven. Open-source y sin fines de lucro.
> **Tus piezas no se envían a ningún servidor**: todo se calcula en tu navegador. La app no tiene colección de piezas; solo recuerda en tu navegador la pieza que estás mejorando durante 12 horas.

---

## ✨ Qué hace

| | Función | En una frase |
|---|---|---|
| 🚦 | **Semáforo** | `Sirve` · `Dudosa` · `No sirve`, con el motivo y qué hacer con la pieza. |
| 📷 | **Lectura por OCR** | Subí, pegá o arrastrá una captura de «Mejorar armamento» y la app lee la pieza sola. |
| 🔴 | **En vivo** | Compartí la pantalla del juego y la app lee cada vez que la pieza cambia. |
| 🧮 | **Score de Fribbels** | Cada roll vale hasta 8 puntos (Velocidad ×2, Prob. crítico ×1.6, Daño crítico ×8/7); máximo de una Épica: 72. |
| 🎭 | **Encaje por rol** | Qué tanto sirve como Bruiser, DPS, Tank, Soporte, etc. |
| 🦸 | **Héroes sugeridos** | **142 héroes** (tiers SS, S y A) con el promedio de sus builds reales: stats y sets más usados. |
| 🔮 | **¿Vale la pena seguir mejorando?** | Simula 300 veces las mejoras que faltan y calcula la probabilidad de terminar en «Sirve» en +15. |
| 🛠️ | **Cómo aprovecharla** | Consejos de modificación, reforja, set y mejora. |

## 🚀 Cómo usarlo

1. **Abrí la app:** [cufa-div.github.io/RollChecker](https://cufa-div.github.io/RollChecker/) (o descargá el repo y abrí `index.html` con doble clic).
2. **Cargá una pieza:** arrastrá la captura, pegala con `Ctrl+V` o elegila con «Elegir imagen». Si algo se leyó mal, «Corregir lectura» te deja editarlo a mano.
3. **Leé el veredicto** y decidí: equiparla, seguir mejorando, modificarla o venderla.

> La lectura usa [Tesseract.js](https://github.com/naptha/tesseract.js), que se descarga desde un CDN: hace falta conexión a internet la primera vez.

## 🔍 Ejemplo real

Un **collar de Velocidad** (Épica, nivel 85, en +6) con principal Prob. crítico 24 %:

| Stat | Valor | Calidad del roll |
|---|---|---|
| Velocidad | 7 (2 tiradas) | 🟢 cerca del máximo |
| HP % | 8 % | 🟢 cerca del máximo |
| DEF % | 7 % | 🟢 cerca del máximo |
| Daño crítico | 12 % (2 tiradas) | 🟡 roll medio |

**Lo que dice la app:**

| Resultado | Valor |
|---|---|
| Veredicto | ✅ **Sirve** · «Siga mejorando hasta +9» |
| Score | **43** / 72 |
| Rolls cerca del máximo | **4 de 6** |
| Mejor rol | **Bruiser** (84 %), luego DPS (63 %) |
| Héroes que más la aprovechan | Mort 82 %, Edward Elric 82 %, Lilias 82 % |
| Chance de terminar en «Sirve» a +15 | ~49 % → *apuesta: solo si te sobran materiales* |

<div align="center">
<img src="docs/analisis.png" alt="Análisis completo de la pieza: stats, encaje por rol, héroes sugeridos y proyección a +15" width="860">
</div>

## 🔮 Cómo funciona la proyección a +15

En cada mejora (+3, +6, +9, +12, +15) la pieza **gana una substat nueva** (si tiene menos de 4) o **sube una existente**. La app repite ese proceso 300 veces con valores al azar y cuenta en cuántas la pieza termina como «Sirve».

| Probabilidad | Consejo |
|---|---|
| 🟢 50 % o más | Vale la pena seguir mejorando |
| 🟡 entre 25 % y 50 % | Apuesta: solo si te sobran materiales |
| 🔴 menos de 25 % | Probablemente no llegue a servir |

> ⚠️ Es una **estimación propia**, no un dato del juego: supone que todas las substats posibles salen con la misma probabilidad y que cada tirada vale un entero al azar entre su mínimo y su máximo. Los cortes (50 % y 25 %) y los umbrales del semáforo son una **propuesta** del autor y se pueden cambiar en `UMBRALES` y `PROYECCION` dentro de `index.html`.

## ⚠️ Mejora masiva (no incluida en esta versión)

La lectura de las **16 piezas** de la pantalla «Mejora masiva» necesita plantillas con los íconos del juego (arte de Smilegate), que **no se redistribuyen** en este repositorio. Sin ese archivo (`datos-iconos.js`) la función queda desactivada y el resto de la app funciona igual.

## 🗂️ Estructura

| Ruta | Contenido |
|---|---|
| `index.html` | La app completa (HTML + CSS + JS, sin build ni dependencias que instalar). |
| `datos-heroes.js` | Base de héroes **generada** (no editar a mano). |
| `datos/generar_heroes.py` | Genera `datos-heroes.js` desde `datos/heroes_epic7db.txt` y las listas de tier `datos/tierA_*.txt`. |
| `investigacion/sets_y_modificacion.md` | Los 24 sets, reglas de modificación y reforja, con fuentes. |

Para regenerar la base de héroes: `python datos/generar_heroes.py`.

## 🙌 Créditos y datos

| Qué | De dónde |
|---|---|
| Fórmulas del Score y coeficientes | [Fribbels Epic 7 Optimizer](https://github.com/fribbels/Fribbels-Epic-7-Optimizer) |
| Stats promedio y sets de los héroes | [epic7db.com](https://epic7db.com), copia del Hero Library de Fribbels (datos del 13/12/2026) |
| OCR | [Tesseract.js](https://github.com/naptha/tesseract.js) |
| Epic Seven y su contenido | © Smilegate |

## 📄 Licencia

Código bajo licencia [MIT](LICENSE): usalo, modificalo y compartilo libremente.
