# Crie um arquivo chamado usuario.py contendo uma função chamada
# consultar_usuario, responsável por retornar um dicionário com as informações de
# um usuário. Desenvolva também uma função chamada obter_nome_usuario,
# responsável por executar consultar_usuario e retornar o nome encontrado. Em
# seguida, crie um arquivo chamado test_usuario.py para desenvolver testes
# automatizados utilizando o Pytest. Implemente uma função chamada
# test_obter_nome_usuario utilizando o decorador @patch do módulo
# unittest.mock para substituir temporariamente a função consultar_usuario.
# Configure o retorno simulado para apresentar um dicionário contendo id=1 e
# nome="Maria". Verifique se obter_nome_usuario retorna o nome esperado e utilize
# assert_called_once() para verificar se a função simulada foi executada exatamente
# uma vez.

def consultar_usuario():
    return {
        "id":1,
        "nome":"Gabriel"
    }

def obter_nome_usuario():
    dicionario = consultar_usuario()
    nome = dicionario["nome"]
    return nome

