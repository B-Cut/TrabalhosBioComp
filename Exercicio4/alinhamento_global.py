from utils import parse_test_file, calc_similarity
import sys

class Alinhamento:
    def __init__(self, s : str, t: str):
        self.s : str = s
        self.t : str = t
        self.g : int = -2


        self.alinha_s : list[str] = []
        self.alinha_t : list[str] = []

        self.similaridade : list[list[int]] = []
    
    # Retorna o valor do ultimo elemento da matriz de similaridade
    def obter_pontos(self):
        return self.similaridade[-1][-1]

    

    def p(self, i: int, j : int):
        if self.s[i] == self.t[j]:
            return 1
        else: return -1

    def calc_similaridade(self):
        m : int = len(self.s) + 1
        n : int = len(self.t) + 1

        a = [[None for j in range(n)] for i in range(m)]

        for i in range(m):
            a[i][0] = i*self.g
        for j in range(n):
            a[0][j] = j*self.g

        i = 1
        j = 1

        while i < m:
            while j < n:
                a[i][j] = max(
                    a[i-1][j] + self.g,
                    a[i-1][j-1] + self.p(i - 1, j - 1),
                    a[i][j-1] + self.g)
                j+= 1
            i += 1
            j = 1

        self.similaridade = a

    def faz_alinhamento(self):
        if len(self.similaridade) == 0:
            self.calc_similaridade()

        self.Alinha(len(self.s), len(self.t))

    # Algoritmo do livro
    def Alinha(self, i : int, j : int):
        # Lida com um edge case onde o algoritmo não conseguia lidar com essa combinação de coordenadas
        # Impossibilitando alinhamentos que começam com '-'
        if i == 0 and j == 1: 
            self.alinha_s.append(self.s[0])
            self.alinha_t.append('-')
        else:
            if i > 0 and self.similaridade[i][j] == self.similaridade[i-1][j] + self.g:
                self.Alinha(i-1, j)
                
                self.alinha_s.append(self.s[i-1])
                self.alinha_t.append('-')
                
            elif i > 0 and j > 0 and self.similaridade[i][j] == self.similaridade[i-1][j-1] + self.p(i-1,j-1):
                self.Alinha(i-1, j-1)
                
                self.alinha_s.append(self.s[i-1])
                self.alinha_t.append(self.t[j-1])
            elif i > 0 and  j> 0 and self.similaridade[i][j] == self.similaridade[i][j-1] + self.g:
                self.Alinha(i, j-1)
                
                self.alinha_s.append('-')
                self.alinha_t.append(self.t[j-1])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"usage: {sys.argv[0]} <strings-file>")
        exit(1)


    pares_test = parse_test_file(sys.argv[1])

    for par in pares_test:
        alin = Alinhamento(par[0], par[1])

        alin.faz_alinhamento()

        s_alinhado = ''.join(alin.alinha_s)
        t_alinhado = ''.join(alin.alinha_t)

        print("S: " + alin.s)
        print("T: " + alin.t)
        print("S Alinhado: " + s_alinhado)
        print("T Alinhado: " + t_alinhado)
        print("Pontuação: " + str(alin.obter_pontos()))
        print(f"Similaridade: %.2f%%" % calc_similarity(s_alinhado, t_alinhado))
        print('='*100)