def parse_test_file(path : str) -> list[list[str]]:
    res = []
    with open(path, 'r') as f:
        buffer = []
        for line in f.readlines():
            if line.strip() == '':
                continue

            buffer.append(line.strip())

            if len(buffer) == 2:
                res.append(buffer)
                buffer = []

    return res

def calc_similarity(s : str, t : str) -> float:
    if len(s) != len(t):
        print("Tamanhos devem ser iguais para calcular a similaridade")
    
    size = len(s)

    equals = 0
    for i in range(size):
        if s[i] == t[i]:
            equals += 1
    
    return float(equals/size * 100)
