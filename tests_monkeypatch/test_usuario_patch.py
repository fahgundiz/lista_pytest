# Implemente uma função chamada
# test_obter_nome_usuario utilizando o decorador @patch do módulo
# unittest.mock para substituir temporariamente a função consultar_usuario.
# Configure o retorno simulado para apresentar um dicionário contendo id=1 e
# nome="Maria". Verifique se obter_nome_usuario retorna o nome esperado e utilize
# assert_called_once() para verificar se a função simulada foi executada exatamente
# uma vez.

from unittest.mock import patch
from exercicios_monkeypatch.ex_usuario_patch import obter_nome_usuario

@patch(
        "exercicios_monkeypatch.ex_usuario_patch.consultar_usuario", 
        return_value={"id":1, "nome":"Maria"}
)
def test_obter_nome_usuario_patch(mock_consultar_usuario):
    resultado = obter_nome_usuario()

    assert resultado == "Maria"
    mock_consultar_usuario.assert_called_once()