import calculator
import pytest



def test_calculate_simple_interest():
    assert calculator.calculate_simple_interest(1,1,1) == 0.01
    assert calculator.calculate_simple_interest(0,0,0) == 0
    assert calculator.calculate_simple_interest(25,10,44) == 110
    with pytest.raises(ValueError):
        calculator.calculate_simple_interest(1,-1,1)

def test_calculate_compound_interest():
    assert calculator.calculate_compound_interest(1,1,1) == 1.01
    assert calculator.calculate_compound_interest(0,0,0) == 0
    assert calculator.calculate_compound_interest(12,50,4) == 60.75
    with pytest.raises(ValueError):
        calculator.calculate_compound_interest(1,-1,1,-2)

def test_calculate_tax():
    assert calculator.calculate_tax(1,1) == 0.01
    assert calculator.calculate_tax(0,0) == 0
    assert calculator.calculate_tax(23,41) == 9.43
    with pytest.raises(ValueError):
        calculator.calculate_tax(1,-1)


