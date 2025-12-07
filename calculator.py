def calculate_simple_interest(principal, rate, time):
    if principal > -1 and rate > -1 and time > -1:
        return principal * rate * time / 100 
    raise ValueError("Аргументы должны быть неотрицательными")


def calculate_compound_interest(principal, rate, time, n=1):
    if isinstance(n, int) == True and n > -1:
        return principal * (1 + rate/(100*n))**(n*time)
    raise ValueError('n должно быть целым положительным числом')

def calculate_tax(amount, tax_rate):
    if tax_rate > -1 and tax_rate < 101:
        return amount * tax_rate / 100
    raise ValueError('tax_rate должен быть между 0 и 100')


