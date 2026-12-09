import unittest

from aula14 import avaliar_criterios, calcular_pontuacao, classificar_senha


class TestPasswordValidator(unittest.TestCase):
    def test_senha_que_atende_todos_os_criterios(self):
        senha = "Senha@123"
        self.assertEqual(calcular_pontuacao(senha), 5)
        self.assertEqual(classificar_senha(5), "Muito forte")

    def test_detecta_todos_os_criterios_individualmente(self):
        criterios = avaliar_criterios("Senha@123")
        self.assertTrue(all(criterios.values()))

    def test_senha_com_apenas_letras_minusculas(self):
        self.assertEqual(calcular_pontuacao("abc"), 1)
        self.assertEqual(classificar_senha(1), "Muito fraca")

    def test_classificacao_de_quatro_criterios(self):
        self.assertEqual(classificar_senha(4), "Forte")


if __name__ == "__main__":
    unittest.main()
