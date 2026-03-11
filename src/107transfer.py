import sys

def usage():
    with open('README/usage.txt', 'r') as f:
        print(f.read())
    exit(0)

def parse_number(input):
    parts = input.split('*')
    array = []
    for part in parts:
        array.append(float(part))
    return array

def horner(array, x):
    res = 0
    for i in range(len(array) - 1, -1, -1):
        res = res * x + array[i]
    return res

def ratio(numerateur, denominateur, x):
    numerateur_value = horner(numerateur, x)
    denominateur_value = horner(denominateur, x)
    if denominateur_value == 0:
        print("Error: Division by zero.", file=sys.stderr)
        exit(84)
    division = numerateur_value / denominateur_value
    return division

def produit(paire, x):
    res = 1.0
    for numerateur, denominateur in paire:
        res *= ratio(numerateur, denominateur, x)
    return res

def main():
    if len(sys.argv) == 2 and sys.argv[1] == "-h":
        return usage()
    if len(sys.argv) <= 1:
        print("Error: No arguments provided.", file=sys.stderr)
        exit(84)
    for arg in sys.argv[1:]:
        if len(arg) == 0:
            print("Error: Empty argument provided.", file=sys.stderr)
            exit(84)
    paire = []
    if (len(sys.argv) - 1) % 2 != 0:
        print("Error: Arguments must be given in num/den pairs.", file=sys.stderr)
        exit(84)
    try:
        for i in range(1, len(sys.argv), 2):
            numerator = sys.argv[i]
            denominator = sys.argv[i + 1]
            numerateur = parse_number(numerator)
            denominator = parse_number(denominator)
            paire.append((numerateur, denominator))
    except:
        print("Error: Invalid number format.", file=sys.stderr)
        exit(84)
    for i in range(1001):
        x = i / 1000
        value = produit(paire, x)
        print(f"{x:.3f} -> {value:.5f}")
    exit(0)

main()
