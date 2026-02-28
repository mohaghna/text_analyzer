def analyze_file(filepath):
    with open(filepath, 'r') as file:
        text = file.read()

    words = len(text.split())
    characters = len(text)
    lines = len(text.splitlines())

    return {
        "words": words,
        "characters": characters,
        "lines": lines
    }


if __name__ == "__main__":
    result = analyze_file("sample.txt")
    print(result)
