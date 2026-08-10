# 🔐 Validador de Senha Interativo

Uma interface web leve, moderna e interativa desenvolvida com HTML, CSS e JavaScript puro para validação de segurança e força de senhas em tempo real.



---

## 📌 Sobre o Projeto

Este projeto consiste em um card de interface do usuário (*UI Card*) focado em segurança da informação e experiência do usuário (*UX*). Ele avalia dinamicamente os critérios de complexidade de uma senha conforme o usuário digita, fornecendo feedback visual imediato através de uma barra de força colorida e uma lista de verificação com ícones dinâmicos.

---

## ✨ Funcionalidades

- **Validação em Tempo Real:** Verificação instantânea de requisitos à medida que os caracteres são inseridos.
- **Indicador de Força Dinâmico:** Barra de progresso com gradiente de cores conforme a pontuação da senha:
  - 🟥 **Muito Fraca / Fraca** (1 a 2 critérios atendidos)
  - 🟨 **Média** (3 critérios)
  - 🟦 **Forte** (4 critérios)
  - 🟩 **Muito Forte** (5 critérios)
- **Alternância de Visibilidade:** Botão interativo para ocultar ou exibir a senha (ícones de olho/olho fechado).
- **Design Moderno:** Interface com efeito *Glassmorphism* (desfoque no fundo), cantos arredondados, responsividade e imagem de fundo customizada.

---

## 📋 Critérios de Validação

A senha é considerada segura quando atende a todos os seguintes requisitos:

1. 📏 **Mínimo de 8 caracteres**
2. 🔠 **Pelo menos uma letra maiúscula** (`A-Z`)
3. 🔡 **Pelo menos uma letra minúscula** (`a-z`)
4. 🔢 **Pelo menos um número** (`0-9`)
5. 🔣 **Pelo menos um caractere especial** (`@$!%*?&`)

---

## 🛠️ Tecnologias Utilizadas

- **HTML5:** Estruturação semântica dos elementos do card e lista de requisitos.
- **CSS3:** Estilização moderna utilizando Flexbox, variáveis de cor, transições suave e efeitos avançados de *backdrop-filter*.
- **JavaScript (Vanilla):** Lógica para manipulação da DOM, expressões regulares (RegEx) para validação dos padrões e controle da barra de força.

---

## 📂 Estrutura do Projeto

```text
.
├── index.html                                 # Código da aplicação (HTML + CSS + JS)
├── Gemini_Generated_Image_3obdpe3obdpe3obd.png # Imagem de plano de fundo do cofre
└── README.md                                  # Documentação do projeto
