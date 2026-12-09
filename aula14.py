"""Validador de força de senha — exercício de linha de comando."""


def avaliar_criterios(senha: str) -> dict[str, bool]:
    """Retorna o resultado de cada critério usado pelo validador web."""
    return {
        "mínimo de 8 caracteres": len(senha) >= 8,
        "letra maiúscula": any(caractere.isupper() for caractere in senha),
        "letra minúscula": any(caractere.islower() for caractere in senha),
        "número": any(caractere.isdigit() for caractere in senha),
        "caractere especial (@$!%*?&)": any(
            caractere in "@$!%*?&" for caractere in senha
        ),
    }


def calcular_pontuacao(senha: str) -> int:
    """Conta quantos dos cinco critérios são atendidos."""
    return sum(avaliar_criterios(senha).values())


def classificar_senha(pontuacao: int) -> str:
    """Converte a pontuação em uma classificação legível."""
    if pontuacao >= 5:
        return "Muito forte"
    if pontuacao == 4:
        return "Forte"
    if pontuacao == 3:
        return "Média"
    if pontuacao == 2:
        return "Fraca"
    return "Muito fraca"


def main() -> None:
    senha = input("Digite a senha para avaliação: ")
    criterios = avaliar_criterios(senha)
    pontuacao = sum(criterios.values())

    for descricao, atendido in criterios.items():
        estado = "OK" if atendido else "PENDENTE"
        print(f"[{estado}] {descricao}")

    print(f"Resultado: {classificar_senha(pontuacao)} ({pontuacao}/5)")


if __name__ == "__main__":
    main()
