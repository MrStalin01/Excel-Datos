"""
1.	Crear, si no existe ya, un  csv de algo que os interese.
2.	Gestionar la creación de nuevas tuplas.
3.	Acceder a un dato de una tupla.archivo
Split()
"""

archivo = "comida.csv"
encabezados = ["nombre", "probado", "tipo", "calorias"]

def crearCSV():
    with open(archivo, "w") as f:
        f.write("archivo")
    print("CSV creado con exito! ")

def añadirTupla(info):
    with open(archivo, "a") as f:
        f.write(info+"\n")
        Tupla1 = ["Espaguetti", "SI", "carne", "1000"]
        f.write(Tupla1)
    print("added con exito! ")

crearCSV()
añadirTupla()