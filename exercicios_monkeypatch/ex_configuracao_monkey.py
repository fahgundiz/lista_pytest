# Crie um arquivo chamado configuracao.py contendo um dicionário chamado
# CONFIG com as chaves ambiente e debug. Inicialize ambiente com o valor
# "producao" e debug com o valor False. Desenvolva uma função chamada
# obter_configuracao responsável por retornar o valor armazenado na chave
# ambiente. Em seguida, crie um arquivo chamado test_configuracao.py para
# desenvolver testes automatizados utilizando o Pytest. Implemente uma função
# chamada test_configuracao que receba a fixture monkeypatch e utilize o método
# setitem() para modificar temporariamente o valor da chave ambiente para "teste".
# Execute a função obter_configuracao e utilize a instrução assert para verificar se o
# valor retornado corresponde ao esperado

CONFIG = {
    "ambiente":"producao",
    "debug":False
}

def obter_configuracao():
    return CONFIG["ambiente"]