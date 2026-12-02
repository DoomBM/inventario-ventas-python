import Historiales
inventario = []
categorias = []
estado = {"siguiente_id": 1}


def mostrar_inventario():
    for producto in inventario:
        print(f"ID: {producto['ID']}")
        print(f"Nombre: {producto['nombre']}")
        print(f"En existencia: {producto['stock']}")
        print(f"Costo: ${producto['costo']}")
        print(f"Precio: ${producto['precio']}")
        print(f"Categoria: {producto['categoria']}")
        print("---------------------------------")

def mostrar_producto(producto):
    print("-" * 30)
    print("       INFORMACIÓN DEL PRODUCTO")
    print("-" * 30)
    print(f"ID: {producto['ID']}")
    print(f"Nombre: {producto['nombre']}")
    print(f"En existencia: {producto['stock']}")
    print(f"Costo: ${producto['costo']} ")
    print(f"Precio: ${producto['precio']}")
    print(f"Categoría: {producto['categoria']}")
    print("-" * 30)

def agregar_producto():
    while True:
        while True:
            nombre = input("Ingrese el nombre del producto (si  no deseas agregar algo escribe 'salir' o 'x'): ").strip()
            if len(nombre) > 0:
                break
            print("El nombre no puede estar vacío. Inténtalo de nuevo.")
        if nombre.lower() in ("x", "salir"):
            break
        while True:
            try:
                costo = float(input("Ingrese el costo del producto: $"))
                if costo >= 0:
                    break
                print("El costo no puede ser negativo.")
            except ValueError:
                print("Ingrese un numero valido")

        while True:
            try:
                precio = float(input("Ingrese el precio: $"))
                if precio > 0:
                    break
                print("El precio debe ser mayor que 0.")
            except ValueError:
                print("Ingrese un precio valido")
        while True:
            try:
                stock = int(input("¿Cuantas unidades deseas agregar?: "))
                if stock >= 0:
                    break
                print("El stock no puede ser negativo.")
            except ValueError:
                print("Esa cantidad no es valida")

        while True:
            categoria = input("¿A que categoria permanece?: ").strip().lower()
            if categoria in categorias:
                break
            else:
                respuesta = input("Esa categoría no existe, ¿deseas agregarla? (si/no): ")
                if respuesta.lower() == "si":
                    categorias.append(categoria)
                    print("Categoria agregada")
                    break

        producto = {
            "ID": estado["siguiente_id"],
            "nombre": nombre,
            "costo": costo,
            "precio": precio,
            "stock": stock,
            "categoria": categoria,
            "activo": True,
        }
        estado["siguiente_id"] += 1
        inventario.append(producto)
        print("\nProducto agregado")


        agregar = input("¿Desea agregar otro producto? (presiona 'S' si es así y enter para salir): ")
        if agregar.upper() == "S":
            continue
        else:
            mostrar_inventario()
            return producto



def editar_categorias():
    while True:
        try:
            editar_categoria = int(input(
                "Elige la opcion que desees:\n"
                "1. Agregar categoria.\n"
                "2. Eliminar categoria.\n"
                "3. Salir.\n"
            ))
            if 1 <= editar_categoria <= 3:
                break
            print("Elige una opcion entre 1 y 3.")
        except ValueError:
            print("Ingrese un numero valido.")

    if editar_categoria == 1:
        agregar = input("Nombre de la categoria: ").strip()
        if agregar:
            categorias.append(agregar)
            print("Categoria agregada.")
        else:
            print("El nombre no puede estar vacio.")

    elif editar_categoria == 2:
        if not categorias:
            print("No hay categorias para eliminar.")
            return

        for i, categoria in enumerate(categorias, start=1):
            print(f"{i}. {categoria}")

        while True:
            try:
                elimina = int(input("Eliminar categoria (pon su numero): "))
                if 1 <= elimina <= len(categorias):
                    categorias.pop(elimina - 1)
                    print("Categoria eliminada.")
                    break
                print("Categoria inexistente.")
            except ValueError:
                print("Ingrese un numero valido.")

    elif editar_categoria == 3:
        return

def encontrar_productos(buscar, solo_activos = False):
    if len(inventario) == 0:
        print("El inventario está vacío.")
        return None

    buscar_str = str(buscar)

    for producto in inventario:
        es_id = buscar_str.isdigit() and producto["ID"] == int(buscar_str)
        es_nombre = producto["nombre"].lower() == buscar_str.lower()
        if es_id or es_nombre:
            if solo_activos and not producto["activo"]:
                return None
            return producto

    return None

def buscar_productos(buscar):
    producto = encontrar_productos(buscar)

    if producto is None:
        print("No se encontró ningún producto con ese nombre o ID.")
        return

    mostrar_producto(producto)

    modificar = input(
        "¿Quieres realizarle alguna modificación? (Escribe 'Y' para aceptar): "
    )

    if modificar.upper() == "Y":
        actualizar_datos(producto["ID"])

def actualizar_datos(buscar):
        for producto in inventario:
            if producto["ID"] == int(buscar):
                while True:
                    modificar = int(input("¿Que deseas cambiar?"
                                      "\n1.Nombre"
                                      "\n2.Stock"
                                      "\n3.Costo"
                                      "\n4.Precio"
                                      "\n5.Categoria"
                                      "\n6.Salir"))
                    if modificar == 1:
                        print(f"El nombre actual de este producto es: {producto['nombre']}")
                        nuevo_nombre = input("Cambiar el nombre a: ").strip()
                        id_actual = producto['ID']
                        if not nuevo_nombre:
                            print("El nombre no puede estar vacio")
                        elif any(producto['nombre'] == nuevo_nombre and producto['ID'] != id_actual for producto in
                               inventario):
                            print("Ese nombre ya está siendo usado por otro producto.")
                        else:
                            producto["nombre"] = nuevo_nombre
                            print("¡Nombre actualizado con éxito!")
                    elif modificar == 2:
                        print(f"El stock actual de este producto es: {producto['stock']}")
                        while True:
                            try:
                                nuevo_stock = int(input("Cambiar el stock a: "))
                                if nuevo_stock >= 0:
                                    producto['stock'] = nuevo_stock
                                    break
                            except ValueError:
                                print("Ingrese un numero valido.")
                    elif modificar == 3:
                        print(f"El costo actual de este producto es de: ${producto['costo']}")
                        while True:
                            try:
                                nuevo_costo = float(input("Cambiar el costo de este producto: "))
                                if nuevo_costo >= 0:
                                    producto['costo'] = nuevo_costo
                                    break
                            except ValueError:
                                print("Ingrese un numero valido.")
                    elif modificar == 4:
                        print(f"El precio actual de este producto es de: ${producto['precio']}")
                        while True:
                            try:
                                nuevo_precio = float(input("Cambiar el precio de este producto: "))
                                if nuevo_precio >= 0:
                                    producto['precio'] = nuevo_precio
                                    break
                            except ValueError:
                                print("Valor invalido")
                    elif modificar == 5:
                        print(f"La categoria actual de este producto es: {producto['categoria']}")
                        cambiar_categoria = input("Cambiar el categoria de este producto: ")
                        if cambiar_categoria in categorias:
                            if cambiar_categoria == producto['categoria']:
                                producto['categoria'] = cambiar_categoria
                        else:
                            print("Esa categoria no existe")
                    elif modificar == 6:
                        return
                    else:
                        print("Opcion invalida.")
        return

def desactivar_producto(buscar):
    if len(inventario) == 0:
        print("No hay elementos en el inventario.")
        return
    for producto in inventario:
        es_id = buscar.isdigit() and producto["ID"] == int(buscar)
        es_nombre = producto["nombre"].lower() == buscar.lower()
        if es_id or es_nombre:
            if not producto["activo"]:
                print(f"El producto '{producto['nombre']}' ya estaba desactivado.")
                return
            confirmar = input(f"¿Seguro que quieres desactivar '{producto['nombre']}'? (Y/N): ")
            if confirmar.upper() == "Y":
                producto["activo"] = False
                print(f"El producto '{producto['nombre']}' ha sido desactivado.")
            else:
                print("Desactivacion cancelada.")
            return
    print("No se encontró ningún producto con ese nombre o ID.")

def activar_producto(buscar):
    if len(inventario) == 0:
        print("No hay elementos en el inventario.")
        return
    for producto in inventario:
        es_id = buscar.isdigit() and producto["ID"] == int(buscar)
        es_nombre = producto["nombre"].lower() == buscar.lower()
        if es_id or es_nombre:
            if producto["activo"]:
                print(f"El producto '{producto['nombre']}' ya estaba activado.")
                return
        producto["activo"] = True
        print(f"El producto '{producto['nombre']}' ha sido activado.")

def poco_stock():
    for producto in inventario:
        if producto["stock"] <= 5:
            print(f"Hay poco stock del producto {producto['nombre']}!!")

def menu_almacen():
    print("=" * 30)
    print("ingrese una opcion valida: "
      "\n1. Agregar nuevo producto. "
      "\n2. Visualizar el inventario. \n"
      "3. Editar categorias. "
      "\n4. Buscar producto. "
      "\n5. Desactivar producto."
      "\n6. Activar producto"
      "\n7. Salir" )
    print("=" * 30)

    poco_stock()
    print()

    mostrar_inventario()

    while True:
        while True:
            try:
                opcion = int(input("Seleccione una opcion: "))
                if 0 < opcion < 8:
                    break
                else:
                    print("Ingrese una opcion entre 1 y 6")
            except ValueError:
                print("Ingrese una opcion valida")

        if opcion ==1:
            agregar_producto()
            break
        elif opcion == 2:
            if not inventario:
                print("No hay productos")

            else:
                mostrar_inventario()

        elif opcion == 3:
            editar_categorias()

        elif opcion == 4:
            buscar_producto = input("¿Que producto buscas?")
            buscar_productos(buscar_producto)
        elif opcion ==5:
            desactivar = input("¿Que producto vas a desactivar?")
            desactivar_producto(desactivar)
        elif opcion ==6:
            activar  = input("¿Que producto volveras a activar?")
            activar_producto(activar)
        elif opcion ==7:
            break

        print()
        print("==========================================================================================")