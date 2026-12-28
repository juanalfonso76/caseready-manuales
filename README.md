# Manuales de CaseReady

Repositorio con todas las ediciones del manual de usuario de CaseReady by formspreparer.com, en español e inglés.

| Carpeta | Contenido |
| --- | --- |
| `ultima-edicion/` | El manual vigente (ES y EN). Ábrelo desde aquí. |
| `versiones/` | Cada edición publicada, en una carpeta con su versión y fecha. No se modifican. |
| `fuente/` | Texto (`es.md`, `en.md`), capturas con datos de prueba y `build.py`, que genera los PDF. |
| `equipo/` | Manual de CaseReady Equipo para firmas: `ultima-edicion/` y `versiones/`. Fuente en `fuente-equipo/`. |
| `CHANGELOG.md` | Qué cambió en cada edición. |

Desde la v18.09, el nombre de cada PDF lleva su idioma y su versión (por ejemplo, «CaseReady - Manual de usuario ES v18.09.pdf»).

**Edición vigente:** Manual de usuario v18.21 · 28 de diciembre de 2026; Manual de CaseReady Equipo v18.21 · 28 de diciembre de 2026

## Cómo publicar una edición nueva

1. Edita `fuente/es.md` y `fuente/en.md` (y la versión y fecha en `fuente/build.py`).
2. Genera los PDF con `python3 build.py`.
3. Copia los PDF a `versiones/<versión>-<fecha>/` y reemplaza los de `ultima-edicion/`.
4. Añade la entrada en `CHANGELOG.md` y haz un commit. Después añade al final de `etiquetas.txt` la línea `manual-<versión> <commit>` y súbela: GitHub crea la etiqueta solo (flujo `.github/workflows/etiquetas.yml`). También vale `git tag` + `git push --tags` desde un equipo que pueda subir etiquetas.

Para ver una edición anterior: `git checkout manual-v12` (y `git checkout main` para volver).

Todas las capturas usan datos ficticios. Algunas capturas antiguas de Novedades muestran avisos reales con los nombres de los casos sustituidos por «Caso 1…4».

## Historial de git

El historial completo (con las etiquetas `manual-v12` y `manual-v13.5`) está en `historial.gitbundle`. Para convertir esta carpeta en un repositorio de git, abre Terminal en ella y ejecuta:

```
git clone historial.gitbundle repo
```

Eso crea la carpeta `repo` con todo el historial. Si quieres, también se puede subir a un repositorio privado de GitHub.
