import datetime


def saudar_usuario():
    """
    Pede ao usuário para digitar seu nome e exibe uma mensagem de saudação.
    """
    try:
        nome = input("Por favor, digite seu nome: ")
        
        if nome.strip():
            print(f"Olá, {nome.strip()}! Seja bem-vindo(a) ao mundo Python.")
        else:
            print("Você não digitou um nome válido.")
    except Exception as e:
        print(f"Ocorreu um erro: {e}")


def somar_dois_numeros():
    """
    Pede ao usuário dois números, calcula a soma e exibe o resultado.
    """
    print("\n--- Calculadora de Soma ---")
    try:
        
        num1_str = input("Digite o primeiro número: ")
        num1 = float(num1_str)

       
        num2_str = input("Digite o segundo número: ")
        num2 = float(num2_str)

        soma = num1 + num2

      
        print(f"A soma de {num1} e {num2} é igual a: {soma}")

    except ValueError:
        
        print("Erro: Entrada inválida. Por favor, digite apenas números.")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")



def calcular_idade_em_anos():
    """
    Pede o ano de nascimento do usuário e calcula a idade aproximada.
    """
    print("\n--- Calculadora de Idade ---")
    try:
       
        ano_atual = datetime.date.today().year

       
        ano_nascimento_str = input("Por favor, digite seu ano de nascimento (ex: 1990): ")
        ano_nascimento = int(ano_nascimento_str)

        
        if ano_nascimento > ano_atual:
            print("Erro: O ano de nascimento não pode ser no futuro.")
            return

        
        idade = ano_atual - ano_nascimento

        print(f"Com base no ano de nascimento {ano_nascimento}, sua idade aproximada é de {idade} anos.")

    except ValueError:
       
        print("Erro: Entrada inválida. Por favor, digite um ano válido (número inteiro).")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")




if __name__ == "__main__":
    print("--- Executando o Programa 1 (Saudação) ---")
    saudar_usuario()

    print("\n--- Executando o Programa 2 (Soma) ---")
    somar_dois_numeros()

    print("\n--- Executando o Programa 3 (Cálculo de Idade) ---")
    calcular_idade_em_anos()