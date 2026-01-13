def benvinguda():
    print("\nBenvingut/da a la calculadora")

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    return a/b

def comprobarFloat():
    while True:
        try:
            return float(input("Introdueix un numero enter: "))
            break

        except ValueError:
            print("Valor invalid")

def comprobarInt():
    while True:
        try:
            return float(input("Introdueix un numero enter: "))
            break

        except ValueError:
            print("Valor invalid")

benvinguda()

while True:
    print("\nOpcions de cálcul")
    print("\n1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5.Sortir")


    opcio = comprobarInt()

    
    match opcio:
            case 1:
                a = comprobarFloat()
                b = comprobarFloat()
                ## resultat = sumar(a,b)
                print("El teu resultat es: ", sumar(a,b))
            
            case 2:
                a = comprobarFloat()
                b = comprobarFloat()
                ## resultat = restar(a,b)
                print("El teu resultat es: ", restar(a,b))
            
            case 3:
                a = comprobarFloat()
                b = comprobarFloat()
                ## resultat = multiplicar(a,b)
                print("El teu resultat es: ", multiplicar(a,b))
            
            case 4:
                a = comprobarFloat()
                b = comprobarFloat()
                ## resultat = dividir(a,b)
                print("El teu resultat es: ", dividir(a,b))

            case 5:
                print("Sortint de la calculdaora..")
                break

            case _:
                print("Opció incorrecte, torna-ho a intentar")