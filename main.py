from calculator import calcular_costo_pedido

cantidad = int(input("Cantidad de zapatillas: "))
metros = float(input("Metros de cable por unidad: "))
tomas = int(input("Cantidad de tomas por unidad: "))
tecla = input("Tiene tecla térmica? (s/n): ")

tiene_tecla = tecla.lower() == "s"

materiales, costo = calcular_costo_pedido(cantidad, metros, tomas, tiene_tecla)

from data import materials as precios

print("\nMateriales necesarios:")
for m, c in materiales.items():
    costo_material = c * precios[m]
    print(f"- {m}: {c} unidades | costo: ${costo_material}")


print(f"\nCosto total estimado: ${costo}")
print(f"Costo por unidad: ${costo / cantidad}")
