import secrets
import string

MINUSCULAS = string.ascii_lowercase
MAIUSCULAS = string.ascii_uppercase
NUMEROS = string.digits
SIMBOLOS = "@#$*"

TAMANHO_MINIMO = 8

def Gerar_senhas(tamanho):
    todos = MINUSCULAS + MAIUSCULAS + NUMEROS + SIMBOLOS

    #isso aqui garante no minimo um caractere de cada tipo
    senha = [
        secrets.choice(MINUSCULAS),
        secrets.choice(MAIUSCULAS),
        secrets.choice(NUMEROS),
        secrets.choice(SIMBOLOS),
    ]
    #ISSO VAI COMPLETAR O RESTO COM CARACTERES DE QUALQUER TIPO
    for _ in range(tamanho - len(senha)):
        senha.append(secrets.choice(todos))

    #vai embaralhar os 4 primeiros nao serem sempre repetidos
    secrets.SystemRandom().shuffle(senha)

    return "".join(senha)

def pedir_tamanho():
    while True:
        entrada = input(f"tamanho da senha (minimo {TAMANHO_MINIMO}): ")

        try:
            tamanho = int(entrada)
        except ValueError:
            print("DIGITE APENAS NUMEROS")
            continue
        if tamanho < TAMANHO_MINIMO:
            print("Algo deu errado você não atigiu o tamanho minimo o minimo são 8 digitos")
            continue

        return tamanho

def main():
    tamanho = pedir_tamanho()
    print("Senha gerada:", Gerar_senhas(tamanho))

def dialogo_simples():
    nome = input("olá qual seu nome?: ")
    print("Olá", nome)
    print()
    print("Obrigado por usar meu gerador de senhas, tenho 16 anos e quero trabalhar na área de segurança!!")


if __name__ == "__main__":
    main()