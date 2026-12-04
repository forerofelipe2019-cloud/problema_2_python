# FASE 5 - EVALUACION FINAL POA
# Problema 2: Promociones de un restaurante
# Estudiante: Daniel Felipe Forero Niampira
# Grupo: 213022_486

# Matriz: [nombre del producto, categoria, precio base]
menu = [
    ["Jugo natural", "Bebidas", 12000],
    ["Limonada", "Bebidas", 8000],
    ["Hamburguesa", "Comidas", 18000],
    ["Pizza personal", "Comidas", 22000],
    ["Cafe especial", "Bebidas", 15000],
    ["Postre de chocolate", "Postres", 9000]
]
# Condiciones de la promocion
categoria_objetivo = "Bebidas"
umbral = 10000
descuento = 0.15

def calcular_precio(producto, categoria_objetivo, umbral, descuento):
    """Calcula el precio final segun la categoria y el umbral."""
    categoria = producto[1]
    precio_base = producto[2]
    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base * (1 - descuento)
    else:
        precio_final = precio_base
    return precio_final

def mostrar_menu(menu, categoria_objetivo, umbral, descuento):
    """Recorre la matriz y muestra el precio base y el precio final."""
    print("=" * 55)
    print("           PROMOCIONES DEL RESTAURANTE")
    print("=" * 55)
    print("Categoria con promocion:", categoria_objetivo)
    print("Descuento:", int(descuento * 100), "%")
    print("Umbral de precio: $", format(umbral, ","))
    print("-" * 55)
    for producto in menu:
        nombre = producto[0]
        precio_base = producto[2]
        precio_final = calcular_precio(
            producto, categoria_objetivo, umbral, descuento
        )
        print("Producto:", nombre)
        print("Precio base: $", format(precio_base, ","))
        print("Precio final: $", format(precio_final, ",.0f"))
        if precio_final < precio_base:
            print("Promocion aplicada: SI")
        else:
            print("Promocion aplicada: NO")
        print("-" * 55)

# Ejecucion principal
mostrar_menu(menu, categoria_objetivo, umbral, descuento)
print("Fin del programa.")
