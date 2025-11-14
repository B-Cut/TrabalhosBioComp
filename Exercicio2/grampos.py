import sys

def complement(a : str, b : str):
    if a not in "ATCG" or b not in "ATCG":
        return None

    if a == "A" and b == "T": return True
    elif b == "A" and a == "T": return True
    elif a == "C" and b == "G": return True
    elif a == "G" and b == "C": return True
    else: return False

def sequence_is_palindromes(a : list[str], b : list[str]) -> bool | None:
    if len(a) != len(b):
        print("Erro, sequências devem ter o mesmo valor")
        return None
    
    for i in range(len(a)):
        if not complement(a[i], b[-1-i]):
            return False
    
    return True

if len(sys.argv) != 3:
    print(f"usage: {sys.argv[0]} <k> <genome-file>")

interval = (88450, 98458)

k = int(sys.argv[1])

if k < 4:
    exit("O valor de K deve ser ao menos 4")

# Um grampo pode ter tamanho de até 20 bases
# Logo, o tamanho de K deve ser tal que ainda seja possĩvel
# Ter uma base entre palindromos
if k*2 - 1 > 20:
    exit("O valor de K é muito grande")

with open(sys.argv[2]) as f:
    data = f.read().replace('\n', '').strip()[interval[0]:interval[1]+1]


i = 0
# Tomamos sequencias de 20 em 20
while i < len(data) - 20:
    middle = 3 # Número de bases entre as seções que estamos testando para grampo
    
    # Se, contando as bases do meio, o tamanho da sequencia for menor que 12,
    # Substituir middle pelo valor minimo para alcançar 12
    if k*2 + middle < 12:
        middle = 12 - k*2

    # sl = slice
    sl = data[i:i+20]
    if len(sl) < 20: # Fim da sequência
        break
    pal_found = False

    while 2*k + middle <= 20 and middle < k and not pal_found:
        start_data = sl[0:k] # Primeiras K bases
        end_data = sl[k+middle:k*2 + middle] # K bases após meio + primeiras K bases
        if sequence_is_palindromes(start_data, end_data):
            print(f"Offset {interval[0]+i}: {sl[0: k*2 + middle]} - {sl[0:k]} {sl[k:k+middle]} {sl[k+middle:k*2+middle]}")
            pal_found = True
        middle += 1
    
    if pal_found:
        # Se encontramos um palindromo, subimos i pelo tamanho do palindromo encontrado
        # evitando overlaps
        i+= k*2 + middle 
    else:
        i+= 1
        
            


