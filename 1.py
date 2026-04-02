while True:
    try:
        numero = int(input("Entre com um número: "))
        print(2/numero)
        break
    except ZeroDivisionError:
        print("Nem zero")
    except ValueError:
        print("NUMERO, entedeu?")  
    except:
        print("Bro, tipo oq?")