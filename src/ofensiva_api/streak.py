def calcular_ofensiva(historico: list[bool]) -> int:
    ofensiva = 0
    for dia in reversed(historico):
        if not dia:
            break
        ofensiva += 1
    return ofensiva