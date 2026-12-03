## Jeymi Alejandra Vargas Velasco
##grupo: 213022_418
## programa:Ingenieria de Telecomunicaciones
## Codigo fuente:Aurtoria propia
# Problema 2: Gestión de menú de restaurante y cálculo de promoción (15%)

def calcular_precio_final(precio_base, categoria, categoria_objetivo, umbral_precio, descuento=0.15):
    """
    Calcula el precio final de un producto.
    Aplica un 15% de descuento si pertenece a la categoría objetivo
    y su precio base es estrictamente mayor al umbral establecido.
    """
    if categoria.strip().lower() == categoria_objetivo.strip().lower() and precio_base > umbral_precio:
        precio_final = precio_base * (1 - descuento)
        aplica_promo = True
    else:
        precio_final = precio_base
        aplica_promo = False
    return precio_final, aplica_promo


def mostrar_menu_promocion(menu, categoria_objetivo, umbral_precio):
    """
    Recorre la matriz del menú y muestra el nombre, precio base y precio final.
    """
    print("=" * 72)
    print(f"PROMOCIÓN: 15% DCTO EN CATEGORÍA '{categoria_objetivo.upper()}' (PRECIO BASE > ${umbral_precio:,.0f})")
    print("=" * 72)
    print(f"{'Producto':<25} {'Categoría':<15} {'Precio Base':>12} {'Precio Final':>14}")
    print("-" * 72)

    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final, aplica_promo = calcular_precio_final(
            precio_base, categoria, categoria_objetivo, umbral_precio
        )

        etiqueta_promo = " (15% dcto)" if aplica_promo else ""
        print(f"{nombre:<25} {categoria:<15} ${precio_base:>11,.2f} ${precio_final:>11,.2f}{etiqueta_promo}")

    print("=" * 72)


def main():
    # Matriz: [Nombre del producto, Categoría, Precio base] (mínimo 6 productos, varias categorías)
    menu_restaurante = [
        ["Bandeja Paisa", "Platos Fuertes", 32000.0],
        ["Ajiaco Santafereño", "Sopas", 24000.0],
        ["Jugo Natural en Agua", "Bebidas", 7000.0],
        ["Limonada de Coco", "Bebidas", 14000.0],
        ["Postre de Natas", "Postres", 9500.0],
        ["Lomo a la Plancha", "Platos Fuertes", 45000.0],
    ]

    categoria_objetivo = "Platos Fuertes"
    umbral_precio = 35000.0

    mostrar_menu_promocion(menu_restaurante, categoria_objetivo, umbral_precio)


if __name__ == "__main__":
    main()
