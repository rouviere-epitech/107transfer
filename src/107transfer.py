import sys

def usage():
    with open('README/usage.txt', 'r') as f:
        print(f.read())
    exit(0)

def main():
    if len(sys.argv) == 2 and sys.argv[1] == "-h":
        usage()

    
main()