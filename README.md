# Sesión 3 (versión introductoria): calidad continua con CI, análisis estático, rendimiento y seguridad

Material de apoyo de la presentación `presentaciones/sesion3_basica.pdf`.
Todo se ejecuta **localmente**, sin Docker ni servidores. Solo `pip-audit` necesita
conexión a internet (consulta la base de vulnerabilidades de PyPI).

| Carpeta | Contenido | Uso en clase |
|---|---|---|
| `ejemplos/lista_compras/inicial/` | Lista de compras con problemas intencionales de calidad | Demostración paso a paso: cada herramienta encuentra «su» problema |
| `ejemplos/lista_compras/final/` | La misma lista de compras con todas las compuertas en verde | Cierre del ejemplo |
| `.../.github/workflows/ci.yml` | Pipeline de GitHub Actions (5 compuertas) | Sección de integración continua |
| `.../ci_local.py` | Ejecuta en el computador los mismos 5 pasos del pipeline | Práctica sin necesidad de GitHub |
| `taller/enunciado/` | Registro de gastos con problemas por corregir y `ci.yml` incompleto | Taller práctico (Partes A, B y C) |
| `taller/solucion/` | Solución de referencia y `RUBRICA.md` (uso exclusivo del docente) | Revisión y socialización |

## Instalación

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate     Linux/macOS: source .venv/bin/activate
pip install pytest pytest-cov ruff bandit pip-audit
```

## Ejecución del ejemplo

```bash
cd ejemplos/lista_compras/inicial
python ci_local.py          # las 5 compuertas en FALLA (punto de partida)

cd ../final
python ci_local.py          # las 5 compuertas en OK
pytest -v                   # 10 passed, cobertura 100 %
```

Resultados esperados en `inicial/` (verificados con Python 3.13, ruff 0.17, bandit 1.9, pip-audit 2.10):

| Paso | Comando | Resultado |
|---|---|---|
| 1 | `ruff check .` | 4 errores: F401 (×2), E711, F841 |
| 2 | `pytest -m "not rendimiento" --cov=compras` | 2 passed; cobertura 62 % < 80 % |
| 3 | `pytest -m rendimiento` | 1 failed: tarda ~3 s (límite 0,5 s) |
| 4 | `bandit -q compras.py` | B105 (contraseña en el código) y B307 (`eval`) |
| 5 | `pip-audit -r requirements.txt` | vulnerabilidades conocidas en `requests==2.25.1` y sus dependencias |

El número exacto de vulnerabilidades que reporta `pip-audit` cambia con el tiempo,
porque la base de datos se actualiza a diario: eso es justamente lo que se quiere mostrar.

## Taller

```bash
cd taller/enunciado
python ci_local.py          # punto de partida: las 5 compuertas en FALLA
pytest                      # 1 failed, 2 passed

cd ../solucion
python ci_local.py          # meta: las 5 compuertas en OK (11 passed, cobertura 100 %)
```

## Para ver el pipeline en GitHub (opcional)

Copie el contenido de `final/` (incluida la carpeta oculta `.github/`) en la raíz de un
repositorio nuevo y haga `git push`. La pestaña **Actions** mostrará la ejecución de los 5 pasos.
