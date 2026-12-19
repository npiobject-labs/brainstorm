# Felicitación de Navidad 2026

Fuera del producto: pieza para enviar por móvil, hecha en la sesión del 17-19 de diciembre de 2026.

| Fichero | Qué es |
|---|---|
| `minimalista.png` / `minimalista.mp4` | Árbol de una sola línea con estrella; lema «Que tu camino te lleve hasta tu estrella.» (8 s, sin audio) |
| `tradicional.png` | Versión tradicional (bolas, estrella de cinco puntas, acebo, nieve). Acebo pequeño: es anterior al último ajuste |
| `tradicional-es.mp4` | Versión final: 7 s de animación; después todo queda fijo salvo la nieve, que cae hasta el final (15,5 s); «Jingle Bells» a 165 ppm, volumen bajo con fundidos |
| `tradicional-zh.mp4` | Igual, con el lema en chino: 愿你一路向着你的星星前行。 |

Regenerar (en `fuentes/`): `node render.js` (PNG), `node trad3.js tradicional.html fes` + ffmpeg (vídeo), `python3 musica5.py 15.5` (audio sintetizado; «Jingle Bells», dominio público).
`tradicional-zh.html` espera la fuente `@fontsource/noto-serif-sc` en `../fuente/package/` (`npm pack @fontsource/noto-serif-sc`).
