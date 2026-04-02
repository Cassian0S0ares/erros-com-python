def salvar_nov_registro():
    arquivo = None
    try:
        nome = input("Digite o nome: ")
        idade = int(input("Digite a idade: "))
        arquivo = open("registro.txt", "a", encoding="utf-8")
        arquivo.write(f"Nome: {nome} | idade: {idade}" "\n")
        print("Dados salvos com sucesso!")
    except ValueError:
        print("Digite um numero válido")
    except IOError as e:
        print(f"Não foi possivel gravar o arquivo {e}")
    except Exception as e:
        print(f"Não sei oq aconteceu {e}")
    finally:
        if arquivo:
            arquivo.close()
            print("Ta fechado paizão")

salvar_nov_registro()  