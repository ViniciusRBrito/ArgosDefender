import time

print("Argos Defenders")
print()

nick = input("Digite seu nick: ")

print(f"Seja bem-vindo {nick} ao mundo de Argos Defenders!")
print()

time.sleep(5)

print("Aqui você escolhe sua classe e defende o Continente Argos")
print("dos Darkness Invasors que querem dominar todas as cidades")
print()

time.sleep(5)

print("Abaixo a nossa lista da classe que você poderá escolher:")
print()

time.sleep(3)

classe = ["Espadachim", "Arqueiro", "Healer", "Tank"]
dano = [500, 80, 20, 200]
defesa = [0, 0, 0, 500]
hp = [1000, 800, 700, 1000]

print(classe[0])
print("Ataque: ", dano[0])
print("Defesa: ", defesa[0])
print("Vida: ", hp[0])
print("Descrição: Classe focada em dano de curta distância, pouca defesa e vida.")
print()
time.sleep(5)

print(classe[1])
print("Ataque: ", dano[1])
print("Defesa: ", defesa[1])
print("Vida: ", hp[1])
print("Descrição: Classe focada em dano á maiores distâncias, pouca defesa e vida.")
print()
time.sleep(5)

print(classe[2])
print("Ataque: ", dano[2])
print("Defesa: ", defesa[2])
print("Vida: ", hp[2])
print("Descrição: Pouco ataque, pouca vida e defesa, mas cura a si mesmo e o time.")
print()
time.sleep(5)

print(classe[3])
print("Ataque: ", dano[3])
print("Defesa: ", defesa[3])
print("Vida: ", hp[3])
print("Descrição: Pouco ataque, mas com muita defesa e muita vida, usado na linha de frente.")
print()
time.sleep(5)

print(f"{nick} Você escolheu", classe[0],"!")
print()
time.sleep(5)

print("Vamos treinar antes da grande batalha, você irá treinar contra", classe[3])
print()
time.sleep(5)

print(f"Você ataca primeiro {nick}!")
print()
time.sleep(5)

novohp = [0,0,0,0]

novohp[0] = hp[0] + defesa[0]
novohp[3] = hp[3] + defesa[3]


novohp[3] = novohp[3] - dano[0]
print(nick, "tirou: ", dano[0], "de HP de", classe[3])
print(classe[3], "ficou com: ", novohp[3] )
print()
time.sleep(5)

print("Agora é a vez de", classe[3])
novohp[0] = novohp[0] - dano[3]
print(classe[0], "ficou com: ", novohp[0] )
print()
time.sleep(5)


print("Agora é a sua vez!")
print()
time.sleep(3)

novohp[3] = novohp[3] - dano[0]
print(nick, "tirou: ", dano[0], "de HP de", classe[3])
print(classe[3], "ficou com: ", novohp[3] )
print()
time.sleep(5)

print("Agora é a vez de", classe[3])
novohp[0] = novohp[0] - dano[3]
print(classe[0], "ficou com: ", novohp[0] )
print()
time.sleep(5)

novohp[3] = novohp[3] - dano[0]
print(nick, "tirou: ", dano[0], "de HP de", classe[3])
print(classe[3], "ficou com: ", novohp[3] )
print()
time.sleep(5)

if(novohp[3] == 0):
    print(nick," venceu como", classe[0], " contra a classe:", classe[3])
    print("Sobreviveu com ",novohp[0]," de HP!")
    print(f"Parabéns {nick}!")








