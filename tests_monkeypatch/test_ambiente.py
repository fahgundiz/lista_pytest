# Crie um arquivo chamado ambiente.py contendo uma função chamada
# obter_ambiente, responsável por consultar a variável de ambiente APP_ENV
# utilizando o módulo os e o método getenv(). Em seguida, crie um arquivo chamado
# test_ambiente.py para desenvolver testes automatizados utilizando o Pytest.
# Implemente duas funções de teste chamadas test_ambiente_teste e
# test_ambiente_ausente. Na primeira, utilize a fixture monkeypatch e o método
# setenv() para configurar temporariamente APP_ENV com o valor "teste". Na
# segunda, utilize o método delenv() para remover temporariamente a variável de
# ambiente. Utilize a instrução assert para verificar se a função retorna "teste" no
# primeiro cenário e None no segundo. Execute os testes utilizando o comando
# pytest -v.
from exercicios_monkeypatch.ex_config_ambiente import obter_ambiente

def test_ambiente_teste(monkeypatch):
    monkeypatch.setenv(
        "APP_ENV",
        "teste"
    )
    resultado = obter_ambiente()

    assert resultado == "teste"

def test_ambiente_ausente(monkeypatch):
    monkeypatch.delenv(
        "APP_ENV",
        raising = False
    )

    resultado = obter_ambiente()

    assert resultado == None