try:
    file= open("arquivo.txt", "r")
    content = file.read()
    print(content)
except FileNotFoundError:
    print("Não achei o arquivo :9")
finally:
    print("Finalizando capitão linguiça")
    if 'file' in locals() and not file.close:
        file.close()
        print("fechado e neutralizado")