#cálculo cdr

def calcular_cdr(diametro_escavacao, diametro_disco):
    return diametro_escavacao / diametro_disco

casos = [(60, 100), (30, 100), (80, 100)]

for escavacao, disco in casos:
    cdr = calcular_cdr(escavacao, disco)
    print("Escavação:", escavacao, "| Disco:", disco, "| CDR:", cdr)