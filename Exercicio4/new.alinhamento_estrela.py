#!/bin/python3

import sys
from alinhamento_global import Alinhamento

def p(a : str, b : str):
    if a == '-' and b == '-': return 0
    elif a == b: return 1
    else: return -1

def determinar_centro(strings : list[str]) -> tuple[list[Alinhamento], str]:
    num_elementos = len(strings) 
    # Inicializa uma matriz vazia
    alinhamentos : list[list[Alinhamento]] = [[None for j in strings] for i in strings]
    for i in range(num_elementos):
        for j in range(i+1, num_elementos):
            # Criamos um objeto alinhamento na posição (i, j) e (j,i)
            alinhamentos[i][j] = Alinhamento(strings[i], strings[j])
            alinhamentos[j][i] = alinhamentos[i][j]  # Referência ao original em (i,j)
            # Para cada string (i,j), calculamos sua similaridade
            alinhamentos[i][j].calc_similaridade()

    centro = -1
    soma_centro = sys.maxsize * -1
    

    # Buscamos na matriz de alinhamentos pela linha com maior soma
    for i in range(num_elementos):
        soma = 0
        for j in range(num_elementos):
            if j == i: 
                continue
            soma += alinhamentos[i][j].obter_pontos()

        if soma > soma_centro:
            centro = i
            soma_centro = soma
    
    # Removemos o caso i == j, que é inicializado como None
    alinhamentos[centro].remove(None)

    # Retorna-se os alinhamentos selecionados e a string determinada como Centro
    return (alinhamentos[centro], strings[centro])

if __name__ == "__main__":
    if len(sys.argv) != 2:
       exit(f"usage: {sys.argv[0]} <string-files>")
       pass

    # Leitura de arquivo de dados
    strings = []
    with open(sys.argv[1]) as file:
        temp = []
        for line in file.readlines():
            if '=' in line:
                strings.append(temp)
                temp = []
                continue
            
            temp.append(line.strip())

        if len(temp) > 0:
            strings.append(temp)
        
    num_teste = 1
    for teste in strings:
        print(f"Teste {num_teste}")
        print()
        print("Valores:")
        for i in teste:
            print('- ' + i)

        print("Resultados: ")
        # Determinamos o centro e os objetos de alinhamento que o contém
        alinhamentos, centro = determinar_centro(teste)
        
        oldCentro = centro     

        # Armazena o valor do centro em cada alinhamento
        toPropagCentros : list[list[str]] = []
        # Armazena o valor das strings alvo em cada alinhamento
        stringsAlvos : list[list[str]] = []

        for i in range(len(alinhamentos)):
            alin = alinhamentos[i]

            # Armazenam a referência ao centro e a string alvo *no objeto alinhamento*
            refCentro : list[str]
            refAlvo : list[str]
            
            if oldCentro == alin.s:
                refCentro = alin.alinha_s
                refAlvo = alin.alinha_t
            else:
                refCentro = alin.alinha_t
                refAlvo = alin.alinha_s
        
            alin.faz_alinhamento()

            toPropagCentros.append(refCentro)
            stringsAlvos.append(refAlvo)

        # Para cada centro alinhado, propague as mudanças em ordem
        for i in range(len(toPropagCentros)):
            # Para cada caractere do centro alinhado
            for j in range(len(toPropagCentros[i])):
                if i > len(centro):
                    break
                if toPropagCentros[i][j] == '-' and centro[j] != '-':
                    centro = centro[:j] + '-' + centro[j:]
                    # Propague para os outros alinhamentos também
                    for k in range(len(stringsAlvos)):
                        stringsAlvos[k] = stringsAlvos[k][:j] + ['-'] + stringsAlvos[k][j:]
                    

        # Alinhamos em relação ao centro
        
        #for alin in alinhamentos:
        #    alin.faz_alinhamento()
        #
        #for alin in alinhamentos:
        #    posCentro = alin.alinha_s if oldCentro == alin.s else alin.alinha_t
        #    if '-' in posCentro:
        #        for i in range(len(posCentro)):
        #            if posCentro[i] == '-' and centro[i] != '-':
        #                centro = centro[:i] + '-' + centro[i:]
        #            if posCentro[i] == '-' and i > len(centro):
        #                centro += '-'
        

        print(centro + " - Centro")
        resultados = [centro]
        for i in alinhamentos:
            string = "".join(i.alinha_t)
            if len(string) < len(centro):
                string += (len(centro) - len(string)) * '-'
            print(string)
            resultados.append(string)

        print()

        sp = 0
        for k in range(len(resultados[0])):
            for i in range(len(resultados)):
                for j in range(i, len(resultados)):
                    sp += p(resultados[i][k], resultados[j][k])
                    

        print("SP-Score: " + str(sp))
        print()
        num_teste += 1
    