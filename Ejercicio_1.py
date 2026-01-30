"""1. Documento csv que te lo haga la IA con 4 preguntas y una correcta
2. Un documento de jugador csv donde se guarda los jugadores
Requerimientos:
-A los jugadores se les pide nombre, si existe va directamente a la partida ya guardada, si no ha jugado empieza de 0
-Al final de la partida se enseñara los aciertos y errores que tiene, si el jugador se ha pasado el juego y quiere volver a jugar
se le reiniciara avisandole
-Si pones ranking como usuario te muestra el ranking de los usuarios si han terminado o no cada usuario y cada error y cada acierto"""
import csv
import os


def puntuaciones():
    archivo_jugadores = 'jugadores.csv'
    if not os.path.exists(archivo_jugadores):
        print("\nNo hay puntuaciones registradas todavía.")
        return

    for jugador in archivo_jugadores[:10]:
        print(f"{jugador['Nombre']:<15} | {jugador['Puntuacion']:<10}")


def Jugar():
    nombre_jugador = input("Introduce tu nombre: ").strip()
    if not nombre_jugador: nombre_jugador = "Jugador"

    puntuacion = 0
    archivo_preguntas = 'Preguntas.csv'
    archivo_jugadores = 'jugadores.csv'

    try:
        with open(archivo_preguntas, mode='r', encoding='utf-8') as f:
            lector = csv.reader(f)
            print(f"Suerte, {nombre_jugador} Responde a las siguientes preguntas: ")

            for fila in lector:
                print(f"-> {fila['Pregunta']}")
                print(f"   A) {fila['Opcion_A']}  B) {fila['Opcion_B']}  C) {fila['Opcion_C']}  D) {fila['Opcion_D']}")

                respuesta = input("Tu respuesta: ").strip().upper()

                if respuesta == fila['Correcta'].upper():
                    puntuacion += 1
    except FileNotFoundError:
        print("Error: Crea primero el archivo 'preguntas.csv'.")
        return

    existe = os.path.isfile(archivo_jugadores)
    with open(archivo_jugadores, mode='a', newline='', encoding='utf-8') as f:
        escritor = csv.writer(f)
        if not existe:
            escritor.writerow(["Nombre", "Puntuacion"])
        escritor.writerow([nombre_jugador, puntuacion])



if __name__ == "__main__":
    Jugar()