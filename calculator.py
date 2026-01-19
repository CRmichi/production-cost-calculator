from data import materials

def calcular_costo_pedido(cantidad, metros_cable, tomas_por_unidad, tiene_tecla):
    total = {}

    total["cable_metro"] = cantidad * metros_cable
    total["ficha_macho"] = cantidad
    total["base_zapatilla"] = cantidad
    total["tornillo"] = cantidad * tomas_por_unidad * 2
    total["embalaje"] = cantidad
    total["contacto"] = cantidad * tomas_por_unidad * 2

    if tiene_tecla:
        total["tecla_termica"] = cantidad

    costo_total = 0

    for material, cant in total.items():
        costo_total += cant * materials[material]
    
    return total, costo_total







    