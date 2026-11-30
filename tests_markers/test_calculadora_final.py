# Crie uma classe chamada Calculadora que possua métodos responsáveis por
# realizar as operações de soma e multiplicação. Em seguida, crie um arquivo
# chamado test_calculadora.py para desenvolver testes automatizados utilizando o
# Pytest. Implemente duas funções de teste chamadas test_somar e
# test_multiplicar. Utilize os Markers personalizados smoke e integration para
# classificar os testes. Registre os Markers no arquivo pytest.ini, incluindo suas
# respectivas descrições. Execute os testes utilizando diferentes combinações de
# filtros pelo terminal, como pytest -m "smoke or integration", pytest -m "smoke and
# integration" e pytest -m "not integration". Utilize a instrução assert para verificar os
# resultados e observe como os operadores and, or e not influenciam na seleção
# dos testes.

import pytest
from exercicios_markers.ex_calculadora_final import Calculadora

@pytest.mark.smoke
def test_somar_calc():
    assert Calculadora().soma(3,2) == 5

@pytest.mark.integration
def test_multiplicacao_calc():
    assert Calculadora().multiplicacao(2,3) == 6

