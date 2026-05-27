TEXTS = [
    '''Situated about 10 miles west of Kemmerer,
Fossil Butte is a ruggedly impressive
topographic feature that rises sharply
some 1000 feet above Twin Creek Valley
to an elevation of more than 7500 feet
above sea level. The butte is located just
north of US 30 and the Union Pacific Railroad,
which traverse the valley.''',
    '''At the base of Fossil Butte are the bright
red, purple, yellow and gray beds of the Wasatch
Formation. Eroded portions of these horizontal
beds slope gradually upward from the valley floor
and steepen abruptly. Overlying them and extending
to the top of the butte are the much steeper
buff-to-white beds of the Green River Formation,
which are about 300 feet thick.''',
    '''The monument contains 8198 acres and protects
a portion of the largest deposit of freshwater fish
fossils in the world. The richest fossil fish deposits
are found in multiple limestone layers, which lie some
100 feet below the top of the butte. The fossils
represent several varieties of perch, as well as
other freshwater genera and herring similar to those
in modern oceans. Other fish such as paddlefish,
garpike and stingray are also present.'''
]

USERS = {
    "bob": "123",
    "ann": "pass123",
    "mike": "password123",
    "liz": "pass123",
}

SEPARATOR = "-" * 40


def clean_word(word: str) -> str:
    return word.strip(".,:;!?\"'()[]{}")


def analyze_text(text: str) -> dict:
    words = [clean_word(w) for w in text.split()]
    words = [w for w in words if w]

    titlecase = sum(1 for w in words if w.istitle())
    uppercase = sum(1 for w in words if w.isupper())
    lowercase = sum(1 for w in words if w.islower())

    numeric_strings = [w for w in words if w.isnumeric()]
    numbers_sum = sum(int(n) for n in numeric_strings)

    lengths = {}
    for w in words:
        l = len(w)
        lengths[l] = lengths.get(l, 0) + 1

    return {
        "total_words": len(words),
        "titlecase": titlecase,
        "uppercase": uppercase,
        "lowercase": lowercase,
        "numeric_count": len(numeric_strings),
        "numeric_sum": numbers_sum,
        "lengths": lengths,
    }


def print_histogram(lengths: dict) -> None:
    print(SEPARATOR)
    print(f"{'LEN':>3}| {'OCCURRENCES':<20}|NR.")
    print(SEPARATOR)
    for length in sorted(lengths):
        count = lengths[length]
        print(f"{length:>3}| {'*' * count:<20}|{count}")


def main() -> None:
    username = input("username:")
    password = input("password:")

    if USERS.get(username) != password:
        print("unregistered user, terminating the program..")
        return

    print(SEPARATOR)
    print(f"Welcome to the app, {username}")
    print(f"We have {len(TEXTS)} texts to be analyzed.")
    print(SEPARATOR)

    selected = input(f"Enter a number btw. 1 and {len(TEXTS)} to select: ")
    if not selected.isdigit():
        print("invalid input, terminating the program..")
        return

    index = int(selected)
    if not 1 <= index <= len(TEXTS):
        print("invalid input, terminating the program..")
        return

    result = analyze_text(TEXTS[index - 1])

    print(SEPARATOR)
    print(f"There are {result['total_words']} words in the selected text.")
    print(f"There are {result['titlecase']} titlecase words.")
    print(f"There are {result['uppercase']} uppercase words.")
    print(f"There are {result['lowercase']} lowercase words.")
    print(f"There are {result['numeric_count']} numeric strings.")
    print(f"The sum of all the numbers {result['numeric_sum']}")

    print_histogram(result["lengths"])


if __name__ == "__main__":
    main()
