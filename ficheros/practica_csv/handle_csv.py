import os
def addRowToCSV(tupla, rutaFichero):
    info = ""
    for i in range(len(tupla) - 1):
        info += f"{tupla[i]},"
    info += f"{tupla[-1]}\n"
    with open(rutaFichero, "a") as f:
        f.write(info)

def createRow():
    partida = input("Introduce la etapa de partida")
    llegada = input("Introduce la etapa de llegada")
    try:
        kms = float(input("Introduce los km de la etapa"))
    except ValueError:
        kms = float(input("Introduce un numero decimal"))
    pregunta = input("¿Hay hostal público?")
    if pregunta == "s":
        hayPublico = True
    else:
        hayPublico = False
    return [partida, llegada, kms, hayPublico]

def acceder_datos(rutaFichero):
    with open(rutaFichero, "r") as f:
        linea = f.readlines()

        for i in range(1, len(linea)):
            datos = linea[i].split(",")

            kms = float(datos[2])
            if kms > 30:
                partida = datos[0]
                llegada = datos[1]
                print(f"Partida: {partida} - Llegada: {llegada} ({kms} km)")

rutaFichero = "etapas-camino.csv"

if(os.path.exists("etapas-camino.csv")):
    print("Existe")
else:
    with open(rutaFichero, "w") as f:
        f.write("Partida, Llegada, KM, Hostal público\n")

def menu():
    opcion = input('1.añadir fila \n'
                   "2. Recibir etapas con más km de los introducidos ")
    return int(opcion)
def imprimiEtapasPorKM():
    with open(rutaFichero, "r", encoding="utf-8") as f:
        linea = f.readline()
        if linea:
            print(f"Aquí iene las etapas de más {kms} kms")
        while linea:
            tupla = linea.split(",")
            if float(tupla[2])> kms:
                print(f"Salida de {tupla[0]} a {tupla[1]}, {tupla[2]} kms ")
                existen = True
            if not existen:
                print("No existe etapa que cumpla caracteristicas")
            linea  = f.readline()
rutaFichero = "etapas-camino.csv"

if (os.path.exists(rutaFichero)):
    print("El fichero existe")
else:
    with open(rutaFichero, "w", encoding="latin")as f:
        f.write("Partida, llegada, KM, Hostal publico \n")