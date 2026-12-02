def read_file(file_name: str) -> list[str]:
    fs = open(file_name)
    return fs.readlines()

def main():
    FILE = 'test.txt'
    read_file(FILE)

if __name__ == "__main__":
    main()