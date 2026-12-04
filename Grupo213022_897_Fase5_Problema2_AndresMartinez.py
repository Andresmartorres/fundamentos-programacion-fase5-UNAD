def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral):
    # Aplica 15% de descuento solo si coincide la categoría y supera el umbral
    if categoria.lower() == categoria_objetivo.lower() and precio_base > umbral:
        return precio_base * 0.85
    return precio_base


def mostrar_reporte_promociones(menu, categoria_objetivo, umbral):
    print("=" * 68)
    print("REPORTE DE PROMOCIONES DEL MENÚ")
    print(f"Condición: Categoría '{categoria_objetivo}' y Precio Base > ${umbral:,.0f}")
    print("=" * 68)
    print(f"{'PRODUCTO':<25} | {'PRECIO BASE':>15} | {'PRECIO FINAL':>15}")
    print("-" * 68)

    for producto in menu:
        nombre, categoria, precio_base = producto
        precio_final = calcular_precio_final(
            categoria, precio_base, categoria_objetivo, umbral
        )
        print(f"{nombre:<25} | ${precio_base:>14,.0f} | ${precio_final:>14,.0f}")

    print("=" * 68)


if __name__ == "__main__":
    # Matriz: [Nombre del producto, Categoría, Precio base]
    menu_restaurante = [
        ["Bandeja Paisa", "Platos Fuertes", 25000],       # Cumple ambas condiciones
        ["Ajiaco", "Platos Fuertes", 22000],  # Cumple ambas condiciones
        ["Pasta Carbonara", "Platos Fuertes", 19000],     # No supera el umbral
        ["Ceviche de Camaron", "Entradas", 24000],        # Otra categoría
        ["Limonada de Coco", "Bebidas", 6000],
        ["Arroz con Leche", "Postres", 8000]
    ]

    mostrar_reporte_promociones(menu_restaurante, "Platos Fuertes", 20000)