from main import soma, eh_maior_de_idade

def test_soma():
    assert soma(2, 3) == 5
    assert soma(-1, 1) == 0
    assert soma(10, 5) == 15

def test_eh_maior_de_idade():
    assert eh_maior_de_idade(18) == True
    assert eh_maior_de_idade(20) == True
    assert eh_maior_de_idade(17) == False
