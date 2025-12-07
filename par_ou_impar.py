# Jogo simples de Par ou Ímpar
# O usuário escolhe, o computador sorteia um número

import random

def jogo():
    print("=== Jogo de Par ou Ímpar ===")
    
    escolha = input("Escolha Par (P) ou Ímpar (I): ").upper()

    if escolha not in ["P", "I"]:
        print("Opção inválida!")
        return

    usuario_num = int(input("Digite um número: "))
    pc_num = random.randint(0, 10)

    soma = usuario_num + pc_num

    print(f"\nVocê jogou {usuario_num}")
    print(f"O computador jogou {pc_num}")
    print(f"Soma = {soma}")

    if soma % 2 == 0:
        resultado = "P"
        print("Deu PAR!")
    else:
        resultado = "I"
        print("Deu ÍMPAR!")

    if escolha == resultado:
        print("🎉 Você venceu!")
    else:
        print("💀 Você perdeu!")


jogo()
