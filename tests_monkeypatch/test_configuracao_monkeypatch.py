# Crie uma classe chamada Configuracao que possua um atributo chamado
# ambiente, inicializado com o valor "producao". Desenvolva uma função chamada
# obter_ambiente que retorne o valor desse atributo. Em seguida, crie um arquivo
# chamado test_configuracao.py para desenvolver testes automatizados utilizando
# o Pytest. Implemente uma função chamada test_obter_ambiente que receba a
# fixture monkeypatch e utilize o método setattr() para modificar temporariamente o
# atributo ambiente para o valor "teste". Execute a função obter_ambiente e utilize a
# instrução assert para verificar se o resultado corresponde ao valor configurado.
# Observe que o Pytest deverá restaurar automaticamente o atributo original após a
# execução do teste.

# class Configuracao:
#     def __init__(self, ambiente):
#         self.ambiente = "producao"

#     def obter_ambiente(self):
#         return self.ambiente
from exercicios_monkeypatch.ex_configuracao_monkeypatch import Configuracao, obter_ambiente

def test_obter_ambiente(monkeypatch):
    monkeypatch.setattr(
        Configuracao,
        "ambiente",
        "teste"
    )
    resultado = obter_ambiente()

    assert resultado == "teste"