
def gerar_trigramas(texto: str):
    palavras = texto.strip().split(' ')
    qta_palavras = len(palavras) - 2
    trigramas = []

    for i in range(qta_palavras):
        trigrama = " ".join(palavras[i:i + 3])
        trigramas.append(trigrama)

    return trigramas


def calcular_similaridade(trigrama_base, trigrama_analise):
    trigrama_base_set = set(trigrama_base)
    trigrama_analise_set = set(trigrama_analise)
    frases_iguais = trigrama_base_set.intersection(trigrama_analise_set)
    return f"{(len(frases_iguais) / len(trigrama_analise)) * 100} %"


if __name__ == '__main__':
    texto_base = "eu gosto de aprender"
    texto_analisado = "eu gosto de aprender coisas novas"

    trigrama_base = gerar_trigramas(texto_base)
    trigrama_analise = gerar_trigramas(texto_analisado)

    print(trigrama_base)
    print(trigrama_analise)

    taxa_similaridade = calcular_similaridade(trigrama_base, trigrama_analise)
    print(taxa_similaridade)
