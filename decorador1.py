def rua(local):
    def nome_rua():
        print("Hoje estou na rua dos combantentes.")
        print("Foi me indicado parar em outra rua mas proxima da sonangol.")
        local()
    return nome_rua

@rua
def chamar_rua():
    print("chamada rua da farmacia Mauro.")

chamar_rua()

