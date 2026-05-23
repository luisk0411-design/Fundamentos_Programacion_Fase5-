# Tarea: Fase 5 - Evaluación Final POA
# Estudiante: Luis Ortega
# Programa: Ingeniería de Sistemas
# Universidad Nacional Abierta y a Distancia (UNAD) - Cartagena
# Problema 4: Videoteca

# Esta es la funcion principal que pide la guia
def contar_peliculas(matriz, anio_limite, nota_minima):
    contador = 0
    nombres = []
    
    # Recorro la matriz con un ciclo for
    for peli in matriz:
        nombre = peli[0]
        anio = peli[1]
        calificacion = peli[2]
        genero = peli[3] 
        
        # Condicion if para ver si cumple el año y la nota al mismo tiempo
        if calificacion >= nota_minima and anio >= anio_limite:
            contador = contador + 1  # le sumo 1 al contador
            nombres.append(f"{nombre} ({genero}, {anio})")   # guardo el nombre, genero y año de la pelicula
            
    return contador, nombres

# Matriz con las 7 peliculas requeridas
videoteca = [
    ["El Padrino", 1972, 9.2, "Drama"],
    ["Interstellar", 2014, 8.6, "Ciencia Ficción"],
    ["Avengers: Endgame", 2019, 8.4, "Acción"],
    ["Spider-Man: Sin Camino a Casa", 2021, 8.2, "Acción"],
    ["Super Mario Bros", 2023, 7.1, "Animación"],
    ["Oppenheimer", 2023, 8.9, "Drama"],
    ["Duna 2", 2024, 8.8, "Ciencia Ficción"]
]

# Mensajes en pantalla y peticion de datos
print("--- PROGRAMA DE VIDEOTECA ---")
anio_usuario = int(input("Ingresa el año limite para buscar: "))
nota_usuario = float(input("Ingresa la calificacion minima (ejemplo 8.0): "))

# Llamo a la funcion y le paso los datos
total_encontradas, lista = contar_peliculas(videoteca, anio_usuario, nota_usuario)

# Imprimir los resultados finales
print("\nResultados de la busqueda:")
print("Total de peliculas encontradas:", total_encontradas)

# Si encontro alguna pelicula, imprimo los nombres
if total_encontradas > 0:
    print("Las peliculas son:")
    for titulo in lista:
        print("- " + titulo)
else:
    print("No se encontraron peliculas con esos datos.")

# Pausa para que la consola no se cierre al hacer doble clic
input("\nPresiona Enter para terminar...")
