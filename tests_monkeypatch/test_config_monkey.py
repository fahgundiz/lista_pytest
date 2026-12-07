# Implemente uma função
# chamada test_configuracao que receba a fixture monkeypatch e utilize o método
# setitem() para modificar temporariamente o valor da chave ambiente para "teste".
# Execute a função obter_configuracao e utilize a instrução assert para verificar se o
# valor retornado corresponde ao esperado

from exercicios_monkeypatch.ex_configuracao_monkey import CONFIG, obter_configuracao

def test_config_dicionario(monkeypatch):
    monkeypatch.setitem(
        CONFIG,
        "ambiente",
        "teste"
    )
    resultado = obter_configuracao()

    assert resultado == "teste"

