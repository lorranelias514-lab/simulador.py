#--lorran elias da conceição--
# laço while para controlar a continuação do jogo
while True:
    resposta = input("deseja continuar jogando?").lower()
    
if resposta == "sim":
    print("voce ainda esta no jogo!")
elif resposta == "nao":
    print("game over!")
else:
    print("opção invalida. digite sim ou nao. ")
    resposta = "sim"