import Almacen
import Ventas
import Compras
import Historiales

print("=== PAPELERIA TODO A LA MANO ===")

print("¿A que seccion iremos hoy?")

while True:
    seccion = input("1. Almacen \n2. Ventas \n3. Compras\n4. Historial de ventas \n5. Historial de compras \n6. Cerrar\n").strip()
    if seccion == "1" or seccion.lower() == "almacen":
        Almacen.menu_almacen()

    elif seccion == "2" or seccion.lower() == "ventas":
        Ventas.venta()

    elif seccion == "3" or seccion.lower() == "compras":
        Compras.compra_de_producto()

    elif seccion == "4" or seccion.lower() == "historial de ventas":
        Historiales.historial_de_ventas()
    elif seccion == "5" or seccion.lower() == "historial de compras":
        print("==historial de compras==")
        Historiales.historial_de_compras()
    elif seccion == "6" or seccion.lower().lower() == "cerrar":
        break
    else:
        continue