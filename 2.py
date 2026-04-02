while True:
    try:
        numero = int(input("Entre com um número: "))
        print(2/numero)
        break
    except (ZeroDivisionError, ValueError):
        print("Coloque um numero que não seja 0") 
    except:
        print("Bro, tipo oq?")