#!/bin/python3

import sys
from alinhamento_global import Alinhamento

def p(a : str, b : str):
    if a == '-' and b == '-': return 0
    elif a == b: return 1
    else: return -1

def determinar_centro(strings : list[str]) -> tuple[list[Alinhamento], str]:
    num_elementos = len(strings)
    alinhamentos : list[list[Alinhamento]] = [[None for j in strings] for i in strings]
    for i in range(num_elementos):
        for j in range(i+1, num_elementos):
            alinhamentos[i][j] = Alinhamento(strings[i], strings[j])
            alinhamentos[j][i] = alinhamentos[i][j]
            alinhamentos[i][j].calc_similaridade()

    centro = -1
    soma_centro = sys.maxsize * -1
    

    for i in range(num_elementos):
        soma = 0
        for j in range(num_elementos):
            if j == i: 
                continue
            soma += alinhamentos[i][j].obter_pontos()

        if soma > soma_centro:
            centro = i
            soma_centro = soma
    
    alinhamentos[centro].remove(None)

    return (alinhamentos[centro], strings[centro])

if __name__ == "__main__":
    if len(sys.argv) != 2:
       exit(f"usage: {sys.argv[0]} <string-files")
       pass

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
        alinhamentos, centro = determinar_centro(teste)
        
        
        for alin in alinhamentos:
            alin.faz_alinhamento()

        for alin in alinhamentos:
            if '-' in alin.alinha_s:
                for i in range(len(alin.alinha_s)):
                    if alin.alinha_s[i] == '-' and centro[i] != 'i':
                        centro = centro[:i] + '-' + centro[i:]
                    if alin.alinha_s[i] == '-' and i > len(centro):
                        centro += '-'
        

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