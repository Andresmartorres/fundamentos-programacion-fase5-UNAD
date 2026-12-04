# fundamentos-programacion-fase5-UNAD
Solución en Python al Problema 2 (cálculo de promociones en el menú de un restaurante) para la Fase 5 - Evaluación Final POA del curso Fundamentos de Programación (213022) - UNAD.


# Fundamentos de Programación (213022) – Fase 5: Evaluación Final POA

* **Universidad:** Universidad Nacional Abierta y a Distancia (UNAD)
* **Programa:** Ingeniería de Sistemas
* **Estudiante:** Andres Martinez
* **Problema seleccionado:** Problema 2 – Gestión de promociones en el menú de un restaurante

## Descripción del problema

El programa gestiona el menú de un restaurante mediante una matriz con el formato `[Nombre del producto, Categoría, Precio base]` y aplica un **15 % de descuento** únicamente a los productos que cumplan dos condiciones simultáneas:

1. Pertenecer a una categoría objetivo previamente definida (`"Platos Fuertes"`).
2. Tener un precio base superior a un umbral establecido (`$30,000`).

Si el producto no cumple ambas condiciones, conserva su precio base original.

## Estructura del repositorio

* `problema2_menu.py`: Código fuente en Python con la matriz de 6 productos, la función de cálculo de descuento (`calcular_precio_final`) y el recorrido para generar el reporte en consola (`mostrar_reporte_promociones`).
* `README.md`: Documentación general de la solución.

## Ejecución

Para ejecutar el programa en una terminal con Python 3 instalado:

```bash
python problema2_menu.py
```
