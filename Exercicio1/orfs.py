from palindromos import palindromes, pals
import sys

start_codons = ['ATG', 'GTG', 'TTG', 'CTG']
stop_codons = ['TAG', 'TGA', 'TAA']

def generateComplement(sequence : str):
    base = ''
    for i in sequence:
        if i == 'T': base += 'A'
        elif i == 'A': base += 'T'
        elif i == 'C': base += 'G'
        elif i == 'G': base += 'C'
    return base

# Checa somente se uma sequencia é ORF
def isORF(sequence : str) -> bool:

    for i in [0, 1, 2]:
        if len(sequence) - i < 6:
            # Se a sequencia é pequena demais para lermos dois codons
            # E a leitura da primeira posição não é ORF
            # Então ela não pode ser ORF
            return False
        start = sequence[i:i+3]
        if start in start_codons:
            return False
        
        sequence_size = len(sequence)

        end = sequence[sequence_size -3 - i : sequence_size - i]
        
        if end in stop_codons:
            return True
        else: return False
        


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print(f'usage: {sys.argv[0]} <sequence_file>')
        exit(-1)

    results = []
    reading_frames = [
        (82583, 83599),
        (297449, 299453)
        ]
    with open(sys.argv[1]) as f:
        data = f.read()
        data = data.strip().replace('\n', '')

        for frame in reading_frames:
        #10 é o maior palindromo que encontramos. Como precisamos de pelo menos dois codons para um ORF, começaremos com palindromos de tamanho 6
            for k in range(6, 10):
                if k % 2 == 1:
                    continue

                palindromes(data[frame[0]:frame[1]], k, frame[0])
                for pal in pals.keys():
                    if isORF(pal):
                        results.append(pal)
                    complement = generateComplement(pal)
                    if isORF(complement):
                        results.append(complement + ' - complemento de: ' + pal)
        
        if len(results) == 0:
            print("Não há palindromos que também são ORF")
            exit(0)

        # Vamos considerar apenas as maiores sequencias, para eleminiar eventuais redundâncias
        print("ORFs encontrados:")
        for pal in results:
            print('\t' + pal)


        
                