# ) Propósito
# Desarrollar una aplicación de consola en Python que modele el funcionamiento básico de un sistema de reserva de entradas de cine, permitiendo:
# - Mostrar cartelera de películas.
# - Buscar películas por nombre o género.
# - Reservar entradas para una película.
# - Ver reservas realizadas y total acumulado.
# - Cancelar reservas.
# Usando solo los contenidos del Módulo 3: tipos de datos, condicionales, ciclos, estructuras de datos y funciones.

# 2) Alcance del ejercicio (MVP)

# 2.1. Cartelera de películas
# En el código se debe definir una cartelera inicial con mínimo 5 películas.
# Cada película debe tener:
# - id (entero y único)
# - título
# - género (ej.: acción, comedia, infantil, drama)
# - precio_entrada (float > 0)

# 2.2. Menú principal
# El menú debe mostrarse así:

# === Sistema de Reserva de Cine ===
# 1) Ver cartelera de películas
# 2) Buscar película por nombre o género
# 3) Reservar entradas
# 4) Ver reservas y total acumulado
# 5) Cancelar todas las reservas
# 0) Salir

# El menú debe repetirse hasta elegir la opción 0.

# 2.3. Reservas
# Las reservas se almacenarán en memoria (lista, diccionario u otra estructura).
# Cada reserva debe almacenar: id, título, cantidad, precio unitario, subtotal.

# Funciones mínimas:
# - Reservar entradas (validar id y cantidad > 0)
# - Ver reservas y total
# - Cancelar reservas

# 2.4. Búsqueda de películas
# Permitir buscar por nombre o género. Mostrar todas las coincidencias.

# 3) Requisitos técnicos
# - Usar int, float, str, bool
# - Usar estructuras compuestas
# - Usar condicionales

peliculas = [
{"id": 1 , "titulo": "Era de Hielo" , "genero" : "infantil", "precio" : 4000 },
{"id": 2 , "titulo": "Spiderman" , "genero" : "acción", "precio" : 4500 }, 
{"id": 3 , "titulo": "Conjuro 3" , "genero" : "terror", "precio" : 5000 },
{"id": 4 , "titulo": "La Novia Cadaver" , "genero" : "infantil", "precio" : 3000 },
{"id": 5 , "titulo": "Que es lo que hiciste el dia de ayer" , "genero" : "comedia", "precio" : 4000}
]
reservas = []

while True:
    print ('''
    === Sistema de Reserva de Cine ===
    1) Ver cartelera de películas
    2) Buscar película por nombre o género
    3) Reservar entradas
    4) Ver reservas y total acumulado
    5) Cancelar todas las reservas
    0) Salir
    ''')
    opcion = input ('Elija una opción: ')
    
    if opcion == '1':
        print ('=== CARTELERA DE PELICULAS === ')
        for pelicula in peliculas:
            print (f'{pelicula["id"]} - {pelicula["titulo"]} | {pelicula["genero"]} | ${pelicula["precio"]}')
                   
        
    elif opcion == '2':
        busqueda = input ('Desea buscar por nombre (n) o por género (g): ').lower()
        if busqueda == "n":
            nombre = input ('Ingrese nombre de película que desea buscar: ').lower()
            encontrado = False
            for pelicula in peliculas:
                if pelicula["titulo"].lower() == nombre:
                    print (f'{pelicula["titulo"]} tiene un precio de ${pelicula["precio"]}')
                    encontrado = True
                    
                
            if encontrado == False:
                print (' Nombre de la película no se encuentra disponible')
        elif busqueda == 'g':
            genero = input ('Ingrese género de la película que desea buscar: ').lower()
            encontrado = False
            for pelicula in peliculas:    
                if pelicula["genero"].lower() == genero:
                    print (f'{pelicula["titulo"]} tiene un precio de ${pelicula["precio"]}')
                    encontrado = True
                    
                
            if encontrado == False:
                print (' No hay películas disponibles del género que ud. desea ')
        else:
            print ('Opción inválida, por favor ingrese "n" si desea buscar por nombre, o "g" si desea buscar por género:  ')
                
                
    elif opcion == '3':
        print('\n--- NUEVA RESERVA ---')

        id_txt = input('Ingrese el ID de la película que desea reservar: ')
        if not id_txt.isdigit():
            print('Error: el ID debe ser un número.')
            continue
        id_reserva = int(id_txt)

        cantidad_txt = input('Ingrese la cantidad de entradas: ')
        if not cantidad_txt.isdigit():
            print('Error: la cantidad debe ser un número.')
            continue
        cantidad = int(cantidad_txt)

        if cantidad <= 0:
            print('Error: la cantidad debe ser mayor a 0.')
            continue

        pelicula_encontrada = None
        for pelicula in peliculas:
            if pelicula["id"] == id_reserva:
                pelicula_encontrada = pelicula
                break

        if pelicula_encontrada:
            subtotal = cantidad * pelicula_encontrada["precio"]

            reservas.append({
                "id": pelicula_encontrada["id"],
                "titulo": pelicula_encontrada["titulo"],
                "cantidad": cantidad,
                "precio_unitario": pelicula_encontrada["precio"],
                "subtotal": subtotal
            })

            print(f'¡Reserva exitosa! Total a pagar por esta reserva: ${subtotal}')
        else:
            print('Error: El ID de la película no existe.')

            
               
    elif opcion == '4':
        if len(reservas) == 0:
            print('No hay reservas todavía')
        else:
            total = 0
            print('--- RESERVAS ---')
            for reserva in reservas:
                print(f'{reserva["titulo"]} | cant: {reserva["cantidad"]} | subtotal: ${reserva["subtotal"]}')
                total += reserva["subtotal"]

            print(f'TOTAL ACUMULADO: ${total}')
       
       
    elif opcion == '5':
        confirmar = input('¿Seguro que deseas cancelar todas las reservas? (s/n): ').lower()

        if confirmar == 's':
            reservas.clear()
            print('Todas las reservas han sido canceladas.')
        else:
            print('Cancelación anulada. No se borraron las reservas.')
        
    elif opcion == '0':
        break
    
    else:
        print ('Ingrese una opción válida')
    
           
           