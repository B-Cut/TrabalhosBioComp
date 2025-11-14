from utils import *
import sys

s : str = ""
t : str = ""

g = -1

def p(i: int, j : int):
    if s[i] == t[j]:
        return 2
    else: return -2


        
def similaridade(s : str, t : str) -> list[list[int]]:
    m : int = len(s) + 1
    n : int = len(t) + 1

    a = [[None for j in range(n)] for i in range(m)]

    # Primeira coluna e primeira linha são inicializadas como 0
    for i in range(m):
        a[i][0] = 0
    for j in range(n):
        a[0][j] = 0

    i = 1
    j = 1

    while i < m:
        while j < n:
            a[i][j] = max(
                a[i-1][j] + g,
                a[i-1][j-1] + p(i - 1, j - 1),
                a[i][j-1] + g)
            j+= 1
        i += 1
        j = 1

    return a

def faz_alinhamento(s : str, t : str, a : list[list[str]]):
    alinha_s = []
    alinha_t = []

    coordenada = (len(s), len(t))
    maior_valor = a[coordenada[0]][coordenada[1]]
    # Não é otimizado, mas mais fácil
    # Olhamos na primeira linha e então na primeira coluna pela maior pontuação
    # Usamos ela como ponto de partida
    for i in range(len(s)+1):
        if a[i][1] > maior_valor:
            maior_valor = a[i][1]
            coordenada = (i, 1)
    for j in range(len(t) + 1):
        if a[1][j] > maior_valor:
            maior_valor = a[1][j]
            coordenada = (1, j)


    Alinha(coordenada[0], coordenada[1], alinha_s, alinha_t, a)

    return (alinha_s, alinha_t)

def Alinha(i : int, j : int, alinha_s : list[str], alinha_t: list[str], a : list[list[int]]):
    if i == 1 and j == 0: tam = 0
    else:
        if i > 0 and a[i][j] == a[i-1][j] + g:
            Alinha(i-1, j, alinha_s, alinha_t, a)
            
            alinha_s.append(s[i-1])
            alinha_t.append('-')
            
        elif i > 0 and j > 0 and a[i][j] == a[i-1][j-1] + p(i-1,j-1):
            Alinha(i-1, j-1, alinha_s, alinha_t, a)
            
            alinha_s.append(s[i-1])
            alinha_t.append(t[j-1])
        elif i > 0 and  j> 0 and a[i][j] == a[i][j-1] + g:
            Alinha(i, j-1, alinha_s, alinha_t, a)
            
            alinha_s.append('-')
            alinha_t.append(t[j-1])

if len(sys.argv) != 2:
    print(f"usage: {sys.argv[0]} <strings-file>")
    exit(1)


pares_test = parse_test_file(sys.argv[1])

for par in pares_test:
    s = par[0]
    t = par[1]

    a = similaridade(s, t)

    alinhamentos = faz_alinhamento(s, t, a)
    s_alinhado = ''.join(alinhamentos[0])
    t_alinhado = ''.join(alinhamentos[1])

    # Removemos os espaços dos alinhamentos para obtermos a string original
    s_filtrado = s_alinhado.replace('-', '')
    t_filtrado = t_alinhado.replace('-', '')

    # Buscamos na string original a posição dos alinhamentos
    offset_s = s.find(s_filtrado)
    offset_t = t.find(t_filtrado)

    print("S: " + s)
    print("T: " + t)
    print("Tamanho S: " + str(len(s)))
    print("Tamanho T: " + str(len(t)))
    print("Tamanho Alinhamento: " + str(len(s_alinhado)))
    print("S Alinhado: " + s_alinhado)
    print("T Alinhado: " + t_alinhado)
    # Offset: posição do alinhamento na string original
    print("Offset S: " + str(offset_s))
    print("Offset T: " + str(offset_t))
    print("Pontuação: " + str(a[len(s)][len(t)]))
    print(f"Similaridade: %.2f%%" % calc_similarity(s_alinhado, t_alinhado))
    print('='*100)