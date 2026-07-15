peliculas = {
    'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
    'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
    'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
    'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
    'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
    'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False]
}

cartelera = {
    'P101': [5990, 40],
    'P102': [7990, 0],
    'P103': [4990, 25],
    'P104': [6990, 12],
    'P105': [8990, 8],
    'P106': [7490, 3]
}

def leer_opcion():
    try:
        opcion = int(input("Ingrese una opción: "))
        if opcion < 1 or opcion > 6:
            print("Valor no válido.")
            leer_opcion()
        return opcion
    except ValueError:
        print("Valor debe ser númerico.")
        input("Presione enter para continuar")

def cupos_genero(genero):
    for codigo in peliculas:
        if genero.lower == [codigo][1]:
            for codigo in cartelera:
                print([codigo][1])

def busqueda_precio(p_min, p_max):
    for codigo in cartelera:
        if p_min >= [codigo][1] and p_max <= [codigo][1]:
            for codigo in peliculas:
                print([codigo][0])

def buscar_codigo(codigo):
    encontrado = False
    for codigo in cartelera:
        if codigo == [codigo]:
    
            encontrado = True

def actualizar_precio(codigo, nuevo_precio):
    encontrado = False
    buscar_codigo(codigo)
    if encontrado == True:
        nuevo_precio = [codigo][0]

def agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos):
    nueva_pelicula = [codigo, [titulo], [genero], [duracion], [clasificacion], [idioma], [es_3d], [precio], [cupos]]
    peliculas.append(nueva_pelicula)
    cartelera.append(nueva_pelicula)

def eliminar_pelicula(codigo):
    encontrado = False
    buscar_codigo()
    if encontrado == True:
        cartelera.remove(codigo)
        peliculas.remove(codigo)

while True:
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por género")
    print("2. Búsqueda de películas por rango de precio")
    print("3. Actualizar precio de película")
    print("4. Agregar película")
    print("5. Eliminar película")
    print("6. Salir")
    print("=====================================")

    opcion = leer_opcion()
    
    if opcion == 1:
        genero = input("Ingrese el género de películas a buscar: ")
        cupos_genero(genero)

    elif opcion == 2:
        p_min = int(input("Ingrese el precio mínimo: "))
        p_max = int(input("Ingrese el precio máximo: "))
        busqueda_precio(p_min, p_max)

    elif opcion == 3:
        codigo = input("Ingrese el código de la película: ")
        nuevo_precio = int(input("Ingrese el nevo precio de la película: "))
        encontrado = False
        buscar_codigo(codigo)
        if encontrado == True:
            actualizar_precio(codigo, nuevo_precio)

    elif opcion == 4:
        try:
            codigo = input("Ingrese el código de la película a agregar: ")
            if codigo.strip == '':
                print("No pueden ser solo espacios vacíos.")
                exit()
            encontrado = False
            buscar_codigo(codigo)
            if encontrado == False:
                continue
        except:
            print("Película ya existente.")

        titulo = input("Ingrese el título de la película a agregar: ")
        if titulo.strip == '':
            print("No pueden ser solo espacios vacíos.")
            exit()

        genero = input("Ingrese el género de la película a agregar: ")
        if genero.strip == '':
            print("No pueden ser solo espacios vacíos.")
            exit()

        try:
            duracion = input("Ingrese la duración de la película a agregar: ")
            if duracion > 0:
                continue
        except:
            print("Valor debe ser mayor a 0.")
            
        clasificacion = input("Ingrese la clasificación de la película a agregar (A, B o C): ")
        if clasificacion != ("A", "B", "C"):
            print("Opción no diponible")
            

        idioma = input("Ingrese el idioma de la película a agregar: ")
        es_3d = input("Ingrese s si la película es 3D, si no lo es ingrese n: ")
        precio = input("Ingrese el precio de la película a agregar: ")
        cupos =  input("Ingrese los cupos de la película a agregar: ")

        agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos)

    elif opcion == 5:
        codigo = input("Ingrese el código: ")
        encontrado = False
        buscar_codigo(codigo)
        if encontrado == True:
            eliminar_pelicula(codigo)


    elif opcion == 6:
        print("Programa finalizado.")
        break 

















