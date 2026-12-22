# Evolucion-de-la-campana-electoral-de-los-partidos-politicos-a-traves-de-redes-sociales-y-su-impacto

Página web del trabajo «Evolución de la campaña electoral de los partidos políticos a través de redes sociales y su impacto», sobre la campaña de las elecciones generales del 29 de noviembre de 2026.

## Qué hay aquí

- `src/plantilla.html`: el texto del trabajo, el diseño y el menú de citas y gráficos.
- `src/fuentes.json`: las 67 citas.
- `src/publicaciones.json`: las 16 publicaciones de X, TikTok e Instagram.
- `src/graficos.json`: los títulos y los pies de los 10 gráficos.
- `img/`: los gráficos, las capturas de las publicaciones y las imágenes de la portada.
- `src/generar.py`: junta todo lo anterior en una sola página, `index.html`.

## Cómo generar la página

Hace falta Python 3.12 o posterior y la librería Pillow:

```bash
pip install pillow
python src/generar.py
```

Se crea `index.html`, que se abre con cualquier navegador. No está guardado en el repositorio porque sale de los demás archivos.
