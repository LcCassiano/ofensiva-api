from ofensiva_api.streak import calcular_ofensiva


def main() -> None:
    historico0 = calcular_ofensiva([True, True, False, True, True, True]) #3
    historico1 = calcular_ofensiva([True, True, False]) #0
    historico2 = calcular_ofensiva([True,False, False, True, True, True, True]) #4
    historico3 = calcular_ofensiva([True, True, True, True, True, True]) #6
    historico4 = calcular_ofensiva([False, True, True]) #2
    ofensiva = calcular_ofensiva([True, False, True, False])
    print(f"Sua ofensiva atual é de {ofensiva} dias.")