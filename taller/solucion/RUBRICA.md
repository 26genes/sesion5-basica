# Rúbrica del taller (uso del docente)

| Criterio | Peso | Excelente (100 %) | Aceptable (60 %) | Insuficiente (0-30 %) |
|---|---|---|---|---|
| Análisis estático (Parte A1) | 15 % | `ruff check .` sin errores; corrige F401, E712 y E722 sin `# noqa`. | Corrige dos de los tres errores, o usa `--fix` sin entender el cambio. | Uno o ningún error corregido, o silencia con `# noqa`. |
| Cobertura (Parte A2) | 25 % | Cobertura ≥ 80 % con pruebas significativas (casos válidos y de error, `parametrize`). | Cobertura ≥ 80 % pero con pruebas sin `assert` útiles o duplicadas. | Cobertura < 80 %. |
| Rendimiento (Parte B1) | 20 % | Prueba en verde con un algoritmo de una sola pasada (`Counter` o diccionario); resultado idéntico. | Prueba en verde con una mejora parcial, o cambia el orden del resultado. | Prueba en rojo, o modifica el límite o los datos de la prueba. |
| Seguridad (Parte B2) | 20 % | Corrige B105 (variable de entorno), B307 (`json.loads`) y B311 (`secrets`); `pip-audit` sin vulnerabilidades. | Corrige dos hallazgos de bandit o deja `pip-audit` en rojo. | Usa `# nosec` o corrige menos de dos hallazgos. |
| Integración continua (Parte C) | 10 % | `ci.yml` con los 5 pasos correctos y en el orden del ejemplo; `ci_local.py` en verde. | `ci.yml` con 3 o 4 pasos. | `ci.yml` sin completar. |
| Informe | 10 % | Tabla completa herramienta · hallazgo · corrección, con una breve justificación de cada cambio. | Tabla incompleta o sin justificación. | Sin informe. |

## Hallazgos esperados en el enunciado

| Herramienta | Hallazgo | Corrección de referencia |
|---|---|---|
| ruff | F401 `import sys` sin uso | Eliminar la importación |
| ruff | E712 `excedido == True` | `return total > presupuesto` |
| ruff | E722 `except:` sin tipo | `except json.JSONDecodeError:` |
| pytest-cov | Cobertura 51 % | Agregar pruebas: queda en 100 % |
| rendimiento | `list.count` dentro de un ciclo: ~3 s con 20 000 gastos | `collections.Counter`: ~0,01 s |
| bandit | B105 token en el código | `os.environ.get("API_TOKEN")` |
| bandit | B307 `eval` | `json.loads` |
| bandit | B311 `random` | `secrets.randbelow` |
| pip-audit | `jinja2==3.1.2` vulnerable | `jinja2==3.1.6` (o la versión segura vigente) |
