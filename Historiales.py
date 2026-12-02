historial_compras = []
historial_ventas = []

def agregar_venta(venta):
    historial_ventas.append(venta)
def agregar_compra(compra):
    historial_compras.append(compra)


def historial_de_ventas():
    if not historial_ventas:
        print("Aún no hay ventas registradas.")
        return

    print("\n================= HISTORIAL DE VENTAS =================")
    for i, venta in enumerate(historial_ventas, start=1):
        pago = venta['datos_pago']

        print(f"\nVenta #{i} | Fecha: {venta['fecha']}")
        print("-" * 55)
        print("Productos vendidos:")

        for item in venta['carrito']:
            subtotal = item['cantidad'] * item['precio']
            print(
                f"  • {item['nombre']} (ID: {item['ID']}) — {item['cantidad']} x ${item['precio']:.2f} = ${subtotal:.2f}")

        print("-" * 55)
        print(
            f"Método de pago: {pago['metodo_pago']} (Recibido: ${pago['monto_recibido']:.2f} | Cambio: ${pago['cambio']:.2f})")
        print(f"TOTAL DE LA VENTA: ${venta['total_compra']:.2f}")
        print("=" * 55)


def historial_de_compras():
    if not historial_compras:
        print("Aún no hay compras registradas.")
        return

    print("\n================ HISTORIAL DE COMPRAS =================")
    for i, compra in enumerate(historial_compras, start=1):
        print("DATO CULPABLE:", compra)
        print(f"\nCompra #{i} | Fecha: {compra['fecha']}")
        print(f"  • Producto ID: {compra['ID']}")
        print(f"  • Cantidad ingresada: {compra['cantidad']} unidades")
        print(f"  • Costo registrado: ${compra['costo']:.2f}")
        print("-" * 55)
