from utils import parse_test_file, calc_similarity
import sys

s : str = ""
t : str = ""

g = -2

def p(i: int, j : int):
    if s[i] == t[j]:
        return 1
    else: return -1

def similaridade(s : str, t : str) -> list[list[int]]:
    m : int = len(s) + 1
    n : int = len(t) + 1
    # Cria uma matriz vazia MxN
    a = [[None for j in range(n)] for i in range(m)]

    # Inicializa primeira coluna e primeira linha
    for i in range(m):
        a[i][0] = i*g
    for j in range(n):
        a[0][j] = j*g

    i = 1
    j = 1

    # Determina a pontuação de cada cêlula da matriz
    while i < m:
        while j < n:
            a[i][j] = max(
                a[i-1][j] + g,
                a[i-1][j-1] + p(i - 1, j - 1),
                a[i][j-1] + g)
            j+= 1
        i += 1
        j = 1

    # Retorna a matriz completa
    return a

# Cria alinha_s e alinha_t, o alinhamento de fato ocorre na função Alinha
def faz_alinhamento(s : str, t : str, a : list[list[str]]):
    alinha_s = []
    alinha_t = []


    Alinha(len(s), len(t), alinha_s, alinha_t, a)

    return (alinha_s, alinha_t)

# Toma posição i e j iniciais, a matriz de alinhamento a e uma referência a alinha_s e alinha_t
# Executa recursivamente até alcançar o "inicio" da matriz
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
    # Determinamos s e t globais
    s = par[0]
    t = par[1]

    a = similaridade(s, t)

    # Recebemos alinha_s e alinha_t
    alinhamentos = faz_alinhamento(s, t, a)

    # os alinhamentos são listas, então convertemos eles para string
    s_alinhado = ''.join(alinhamentos[0])
    t_alinhado = ''.join(alinhamentos[1])

    print("S: " + s)
    print("T: " + t)
    print("S Alinhado: " + s_alinhado)
    print("T Alinhado: " + t_alinhado)
    print("Pontuação: " + str(a[len(s)][len(t)]))
    print(f"Similaridade: %.2f%%" % calc_similarity(s_alinhado, t_alinhado))
    print('='*100)