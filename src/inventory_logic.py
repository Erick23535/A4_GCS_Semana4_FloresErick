# Modulo de Inventario - StockMaster
def registrar_producto(nombre, cantidad, lote=None, fecha_caducidad=None):
    if fecha_caducidad and not lote:
        return "Error: Requisito CR-004 - Lote obligatorio para perecederos."
    return f"Producto {nombre} registrado."# Validado para CR-004-SEM4-FLORES-ERICK
