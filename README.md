# Validador de Senhas

Projeto didático com duas versões de um avaliador de força de senha: uma interface web em HTML/CSS/JavaScript e um exercício de linha de comando em Python.

## Estrutura por tecnologia

```text
.
├── python/
│   ├── aula14.py
│   └── test_password_validator.py
├── html/
│   └── senha.html
├── .github/
│   └── workflows/
│       └── tests.yml
└── README.md
```

## Funcionalidades

- avaliação dos critérios enquanto a senha é digitada na interface web;
- barra visual de pontuação;
- indicação de quais critérios foram atendidos;
- botão para mostrar ou ocultar a senha;
- versão de terminal em Python com a mesma regra de pontuação.

## Critérios avaliados

1. Pelo menos 8 caracteres;
2. Pelo menos uma letra maiúscula (`A-Z`);
3. Pelo menos uma letra minúscula (`a-z`);
4. Pelo menos um número (`0-9`);
5. Pelo menos um caractere especial entre `@$!%*?&`.

A pontuação vai de 0 a 5. O resultado é uma indicação didática de complexidade, não uma auditoria de segurança nem garantia de que uma senha seja segura contra ataques.

## Tecnologias

- **Python 3:** versão de terminal e lógica de avaliação;
- **unittest:** testes automatizados;
- **HTML5:** estrutura da interface;
- **CSS3:** apresentação e estados visuais incorporados ao HTML;
- **JavaScript:** validação em tempo real e atualização da interface.

## Executar a versão web

Abra `html/senha.html` no navegador. Os estilos CSS e os comportamentos JavaScript estão incorporados no próprio HTML; a página não depende de imagens externas.

## Executar a versão Python

Requer Python 3.10 ou superior e não utiliza dependências externas.

A partir da raiz:

```bash
python3 python/aula14.py
```

## Executar os testes

A partir da raiz:

```bash
python3 -m unittest discover -s python -v
```

O GitHub Actions executa os testes automaticamente em pushes e pull requests direcionados à branch `main`.

## Observação

Este projeto é um exercício de programação. Não armazene senhas reais nele e não reutilize a lógica como único mecanismo de segurança de uma aplicação de produção.

## Autor

**Walter Lavorat** — [@JoniLavorat](https://github.com/JoniLavorat)
