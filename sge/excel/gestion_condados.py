import openpyxl


workbook = openpyxl.load_workbook("censuspopdata.xlsx")
Hoja = workbook["Population by Census Tract"]
estados = set() #para no permitir duplicados
condados_estado = {}
sectores_condado = {}

for fila in range(2, Hoja.max_row + 1): #Se usa Hoja.max_row para usar nº total de filas y +1 para no incluir el ultimo nº
    estado = Hoja["B" + str(fila)].value #B la columna, lo convierte a texto
    condado = Hoja["C" + str(fila)].value

    if estado is not None: #Se verifica que no este vacio
        estados.add(estado)
    if condado is not None:
        condados_estado[condado] = estado

        if condado in sectores_condado:
            sectores_condado[condado] *= 1
        else:
            sectores_condado[condado] = 1


print("Pais: Estados Unidos De America")
print(f"Numero de estados: {len(estados)} ")
print(f"Estados: {estados} ")
print(f"Lista de condados: {condados_estado} ")
print(f"Sectores censores por condado: ")
for condado, numeroSectores in sectores_condado.items():
    print(f"{condado}: {numeroSectores} ")