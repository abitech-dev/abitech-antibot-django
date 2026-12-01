# 0001. Ramas y publicación

- Estado: aceptada
- Fecha: 2026-12-01

## Contexto

Este repositorio es un paquete público de PyPI. No tiene servidor ni
imagen de Docker. Lo que se entrega es una versión en PyPI, que los
proyectos instalan con `pip` o `uv add`. Solo la última versión recibe
arreglos, y nadie de fuera del equipo aprueba una entrega. Es la misma
situación que `abitech-antibot-laravel`.

## Decisión

- **`branching/github-flow`.** `main` es la única rama larga. El trabajo
  va en `feature/*` o `fix/*`, siempre por PR, y `ci.yml` corre en cada PR.
- **`release/merge-to-main`.** Publicar es unir el PR que pasa la sección
  `[Sin publicar]` del CHANGELOG a una versión con fecha y sube `version`
  en `pyproject.toml`. Al llegar a `main`, `release.yml` publica en PyPI
  con *trusted publishing* y crea la etiqueta `vX.Y.Z`.
- **`environments/local-prod`.** `local` es la PC o el proyecto que prueba
  el paquete y `prod` es la versión publicada en PyPI.

## Consecuencias

- Las mismas prácticas que los paquetes Composer de abitech.
- Una versión publicada no se vuelve a subir; un arreglo sale en la
  siguiente, porque PyPI no deja reemplazar un archivo publicado.
- Si un día hay que mantener dos versiones a la vez, se revisa esta
  decisión con la skill `choosing-delivery-strategy`.
