### ** Exercici calculadora ** 

# Definim les funcions que utilitzarem en un futur

# Funció per donar la benvinguda
def benvinguda():
    print("\nBenvingut/da a la calculadora")

# Funció per sumar 2 valors
def sumar(a, b):
    return a + b

# Funció per restar 2 valors
def restar(a, b):
    return a - b

# Funció per multiplicar 2 valors
def multiplicar(a, b):
    return a * b

# Funció per dividir 2 valors
def dividir(a, b):
    return a/b

# Funció per comprobar si el valor que dona l'usuari es el correcte (Comprobació float)
def comprobarFloat():
    while True:
        try:
            return float(input("Introdueix un numero: "))
            break

        except ValueError:
            print("Valor invalid")

# Funció per comprobar si el valor que dona l'usuari es el correcte (Comprobació int)
def comprobarInt():
    while True:
        try:
            return float(input("Introdueix l'opció que vols: "))
            break

        except ValueError:
            print("Valor invalid")

benvinguda()

# S'inicia el loop del menú
while True:
    print("\nOpcions de cálcul")
    print("\n1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5.Sortir")

    # Es comproba si el valor introduït es el correcte
    opcio = comprobarInt()

    
    match opcio:
        # Es comproba els 2 valors y es sumen
        case 1:
            a = comprobarFloat()
            b = comprobarFloat()
            print("El teu resultat es: ", sumar(a,b))
        
        # Es comproba els 2 valors y es resten
        case 2:
            a = comprobarFloat()
            b = comprobarFloat()
            print("El teu resultat es: ", restar(a,b))
        
        # Es comproba els 2 valors y es multipliquen
        case 3:
            a = comprobarFloat()
            b = comprobarFloat()
            print("El teu resultat es: ", multiplicar(a,b))
        
        # Es comproba els 2 valors y es divideixen
        case 4:
            a = comprobarFloat()
            b = comprobarFloat()
            print("El teu resultat es: ", dividir(a,b))

        # Surt de la calculadora
        case 5:
            print("Sortint de la calculdaora..")
            break
        
        # Si l'opció donada es incorrecte, imprimeix un missatge d'error.
        case _:
            print("Opció incorrecte, torna-ho a intentar")