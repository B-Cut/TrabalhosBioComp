import sys

pals = {}

def palindromes(sequence : str, k : int, start_point: int) -> list:
    i = 0
        # A lógica aqui é que, para que uma sequencia de DNA seja de fato um palindromo
        # Então elementos opostos numa mesma fita devem "se conectar".
        # Por ex:
        # 5' ... TATA ... 3'
        # 3' ... ATAT ... 5'

    while i < len(sequence) - k - 1:
        start = i
        end = i + k - 1
        isPalindrome = True
        while end > start:
            if not isComplement(sequence[start], sequence[end]):
                isPalindrome = False
                break
            
            start += 1
            end -= 1
        
        if isPalindrome:
            if sequence not in pals.keys():
                pals.update({sequence[i:i + k]: [(start_point + i)]})
            else:
                new_offset_list = pals[sequence] + [(start_point+i)]
                pals.update({sequence[i:i + k]: new_offset_list})

        
        i += 1


def isComplement(a : str, b : str) -> bool | None:
    if a not in 'ATCG' or b not in 'ATCG':
        print('Valor inválido na sequencia de DNA')
        print(a + ',' + b)
        return None

    if a == 'A' and b == 'T':
        return True
    elif a == 'T' and b == 'A':
        return True
    elif a == 'C' and b == 'G':
        return True
    elif a == 'G' and b == 'C':
        return True
    else:
        return False

if __name__  == "__main__":
    if len(sys.argv) != 3:
        print(f"Uso: {sys.argv[0]} <arquivo> <tamanho_do_palindromo>")
        exit(-1)

    k = int(sys.argv[2])
    if k % 2 == 1:
        print("O tamanho do palindromo deve ser par")
        exit(-2)

    reading_frames = [
        (82583, 83599),
        (297449, 299453)
        ]
    with open(sys.argv[1]) as f:
        data = f.read()
        data = data.strip().replace('\n', '')

        for frame in reading_frames:
            palindromes(data[frame[0]:frame[1]], k, frame[0])
        


    if len(pals.keys()) == 0:
        print("Não há palindromos de tamanho " + str(k) + "!")
    else:
        print("Lista de palindromos de tamanho " + str(k) + ':')
        for pal in pals.keys():
            print("Sequencia: " + pal)
            print("Aparece nas posições: " + ', '.join([str(x) for x in pals[pal]]))
            print("=============================================")        
