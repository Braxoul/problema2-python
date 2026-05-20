# función para calcular el precio
def calcular_precio_final(precio_base, categoria_producto, categoria_objetivo, umbral_precio):
    # Calcula el precio final aplicando un 15% de descuento si cumple las condiciones.

    # Verificamos si la categoría coincide Y si el precio supera el umbral
    if categoria_producto == categoria_objetivo and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
        return precio_final
    else:
        # si no cumple, el precio se mantiene igual
        return precio_base

# matriz con los 6 productos
menu = [
    ["Hamburguesa Doble", "Plato Principal", 25000],
    ["Pizza Familiar", "Plato Principal", 45000],
    ["Sopa de Tomate", "Entrada", 12000],
    ["Limonada Cerezada", "Bebida", 8000],
    ["Cerveza Artesanal", "Bebida", 15000],
    ["Brownie con Helado", "Postre", 18000],
    ["Lasaña de Carne", "Plato Principal", 22000]
]

# reglas de la promoción actual
categoria_promo = "Plato Principal"
umbral_promo = 23000

# logica de negocio y salida: recorrer la matriz y mostrar resultados
print("--- SISTEMA DE GESTIÓN DE PRECIOS Y PROMOCIONES ---")
print(f"Promoción activa: 15% de descuento en '{categoria_promo}' con precio mayor a ${umbral_promo}\n")

for producto in menu:
    # Extraemos los datos de la sub-lista para mayor claridad
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    
    # Llamamos a la función
    precio_final = calcular_precio_final(precio_base, categoria, categoria_promo, umbral_promo)
    
    # Imprimimos el resultado
    if precio_final < precio_base:
        print(f"- {nombre} | Base: ${precio_base} | Final: ${int(precio_final)} (¡Descuento aplicado!)")
    else:
        print(f"- {nombre} | Base: ${precio_base} | Final: ${int(precio_final)}")