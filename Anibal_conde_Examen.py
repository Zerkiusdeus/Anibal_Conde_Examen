def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
        except ValueError:
            print("Debe seleccionar una opción válida")
            continue
        if 1 <= opcion <= 6:
            return opcion
        else:
            print("Debe seleccionar una opción válida")


def unidades_categoria(categoria, productos, stock):
    total = 0
    for codigo, datos in productos.items():
        if datos[1].lower() == categoria.lower():
            total += stock[codigo][1]
    print(f"El total de unidades disponibles es: {total}")


def busqueda_precio(p_min, p_max, productos, stock):
    resultados = []
    for codigo, datos in stock.items():
        precio = datos[0]
        unidades = datos[1]
        if p_min <= precio <= p_max and unidades != 0:
            nombre = productos[codigo][0]
            resultados.append(f"{nombre}-{codigo}")

    resultados.sort()

    if resultados:
        print(f"Los productos encontrados son: {resultados}")
    else:
        print("No hay productos en ese rango de precios.")


def buscar_codigo(codigo, stock):
    return codigo.upper() in stock


def actualizar_precio(codigo, nuevo_precio, stock):
    codigo = codigo.upper()
    if buscar_codigo(codigo, stock):
        stock[codigo][0] = nuevo_precio
        return True
    return False


def validar_texto(dato):
    return dato.strip() != ""


def validar_peso(peso):
    return peso > 0


def validar_sn(dato):
    return dato.lower() in ("s", "n")


def validar_precio(precio):
    return precio > 0


def validar_unidades(unidades):
    return unidades >= 0


def agregar_producto(codigo, nombre, categoria, marca, peso_kg, es_importado,
                      es_para_cachorro, precio, unidades, productos, stock):
    codigo = codigo.upper()
    if buscar_codigo(codigo, stock):
        return False

    productos[codigo] = [nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro]
    stock[codigo] = [precio, unidades]
    return True


def eliminar_producto(codigo, productos, stock):
    codigo = codigo.upper()
    if buscar_codigo(codigo, stock):
        del productos[codigo]
        del stock[codigo]
        return True
    return False


def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de productos por rango de precio")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("=====================================")


def opcion_1(productos, stock):
    categoria = input("Ingrese categoría a consultar: ")
    unidades_categoria(categoria, productos, stock)


def opcion_2(productos, stock):
    while True:
        try:
            p_min = int(input("Ingrese precio mínimo: "))
            p_max = int(input("Ingrese precio máximo: "))
        except ValueError:
            print("Debe ingresar valores enteros")
            continue

        if p_min < 0 or p_max < 0 or p_min > p_max:
            print("Debe ingresar valores enteros")
            continue

        break

    busqueda_precio(p_min, p_max, productos, stock)


def opcion_3(stock):
    while True:
        codigo = input("Ingrese código del producto: ")

        try:
            nuevo_precio = int(input("Ingrese nuevo precio: "))
            if nuevo_precio <= 0:
                raise ValueError
        except ValueError:
            print("Debe ingresar un precio entero positivo")
        else:
            actualizado = actualizar_precio(codigo, nuevo_precio, stock)
            if actualizado:
                print("Precio actualizado")
            else:
                print("El código no existe")

        respuesta = input("¿Desea actualizar otro precio (s/n)?: ")
        if respuesta.lower() != "s":
            break


def opcion_4(productos, stock):
    codigo = input("Ingrese código del producto: ")
    if not validar_texto(codigo):
        print("El código no puede estar vacío")
        return
    if buscar_codigo(codigo, stock):
        print("El código ya existe")
        return

    nombre = input("Ingrese nombre: ")
    if not validar_texto(nombre):
        print("El nombre no puede estar vacío")
        return

    categoria = input("Ingrese categoría: ")
    if not validar_texto(categoria):
        print("La categoría no puede estar vacía")
        return

    marca = input("Ingrese marca: ")
    if not validar_texto(marca):
        print("La marca no puede estar vacía")
        return

    try:
        peso_kg = float(input("Ingrese peso (kg): "))
    except ValueError:
        print("El peso debe ser un número")
        return
    if not validar_peso(peso_kg):
        print("El peso debe ser mayor que cero")
        return

    es_importado_txt = input("¿Es importado? (s/n): ")
    if not validar_sn(es_importado_txt):
        print("Debe ingresar 's' o 'n'")
        return
    es_importado = es_importado_txt.lower() == "s"

    es_cachorro_txt = input("¿Es para cachorro? (s/n): ")
    if not validar_sn(es_cachorro_txt):
        print("Debe ingresar 's' o 'n'")
        return
    es_para_cachorro = es_cachorro_txt.lower() == "s"

    try:
        precio = int(input("Ingrese precio: "))
    except ValueError:
        print("El precio debe ser un número entero")
        return
    if not validar_precio(precio):
        print("El precio debe ser mayor que cero")
        return

    try:
        unidades = int(input("Ingrese unidades: "))
    except ValueError:
        print("Las unidades deben ser un número entero")
        return
    if not validar_unidades(unidades):
        print("Las unidades deben ser mayores o iguales a cero")
        return

    agregado = agregar_producto(codigo, nombre, categoria, marca, peso_kg, es_importado,
                                 es_para_cachorro, precio, unidades, productos, stock)
    if agregado:
        print("Producto agregado")
    else:
        print("El código ya existe")


def opcion_5(productos, stock):
    codigo = input("Ingrese código del producto: ")
    eliminado = eliminar_producto(codigo, productos, stock)
    if eliminado:
        print("Producto eliminado")
    else:
        print("El código no existe")


def main():
    productos = {
        'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True, False],
        'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False, False],
        'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
        'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
        'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
        'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False],
    }

    stock = {
        'M001': [32990, 12],
        'M002': [9990, 0],
        'M003': [5490, 25],
        'M004': [7990, 5],
        'M005': [11990, 7],
        'M006': [24990, 3],
    }

    while True:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            opcion_1(productos, stock)
        elif opcion == 2:
            opcion_2(productos, stock)
        elif opcion == 3:
            opcion_3(stock)
        elif opcion == 4:
            opcion_4(productos, stock)
        elif opcion == 5:
            opcion_5(productos, stock)
        elif opcion == 6:
            print("Programa finalizado.")
            break


if __name__ == "__main__":
    main()