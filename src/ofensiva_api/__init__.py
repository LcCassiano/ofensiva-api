from ofensiva_api.streak import calcular_ofensiva


def main() -> None:
    cenario_1 = calcular_ofensiva([True, True, False, True, True, True]) #3
    cenario_2 = calcular_ofensiva([True, True, False]) #0
    cenario_3 = calcular_ofensiva([True, False, False, True, True, True, True]) #4
    cenario_4 = calcular_ofensiva([True, True, True, True, True, True]) #6
    cenario_5 = calcular_ofensiva([False, True, True]) #2
    ofensiva = calcular_ofensiva([True, False, True, False])
    print(f"Sua ofensiva atual é de {ofensiva} dias.")
    print(f"Sua ofensiva atual é de {cenario_1} dias.")
    print(f"Sua ofensiva atual é de {cenario_2} dias.")
    print(f"Sua ofensiva atual é de {cenario_3} dias.")
    print(f"Sua ofensiva atual é de {cenario_4} dias.")
    print(f"Sua ofensiva atual é de {cenario_5} dias.")
