# Exercício 1
# Crie um arquivo chamado servico.py contendo uma função chamada
# consultar_api, responsável por retornar a mensagem "Dados reais da API".
# Desenvolva também uma função chamada obter_dados, responsável por executar
# consultar_api e retornar seu resultado. Em seguida, crie um arquivo chamado
# test_servico.py para desenvolver testes automatizados utilizando o Pytest.
# Implemente uma função chamada test_obter_dados utilizando o recurso patch do
# módulo unittest.mock para substituir temporariamente a função consultar_api.
# Configure o retorno simulado para apresentar a mensagem "Dados simulados".
# Utilize a instrução assert para verificar se obter_dados retorna o conteúdo
# esperado sem executar a função original.

def consultar_api():
    return "Dados reais da API"

def obter_dados():
     return consultar_api()