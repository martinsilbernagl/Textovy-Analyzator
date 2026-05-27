# Projekt 1 – Textový analyzátor

Implementace zadání ze souboru `1 (z wordu).pdf`. Aplikace v `main.py`
ověří uživatele, nechá vybrat jeden z připravených textů a následně nad
ním vypočítá základní statistiky i histogram délek slov.

## Soubory

- `main.py` – kompletní řešení projektu v jednom souboru
- `README.md` – dokumentace ke spuštění a chování programu
- `1 (z wordu).pdf` – čitelnější varianta zadání

> Pozn.: Samotná aplikace zůstává v jediném souboru `main.py`, aby
> odpovídala podmínce zadání.

## Požadavky

- Python 3.8+
- bez externích balíčků pro běh programu

## Spuštění

```bash
cd /root/projekty/powerbi/1
python3 main.py
```

## Přihlášení uživatele

Program vyžaduje správnou dvojici jméno + heslo. Nestačí, aby existovalo
samostatně jméno nebo heslo, musí sedět konkrétní kombinace:

- `bob` / `123`
- `ann` / `pass123`
- `mike` / `password123`
- `liz` / `pass123`

Pokud přihlášení nesedí, program vypíše:

```text
unregistered user, terminating the program..
```

## Výběr textu

Po úspěšném přihlášení aplikace nabídne počet dostupných textů podle
aktuální délky `TEXTS`, takže není navázaná na pevné číslo 3. Uživatel pak
zadá číslo vybraného textu.

Program se korektně ukončí při těchto chybových stavech:

- neplatné přihlášení,
- výběr textu mimo rozsah,
- vstup, který není číslo.

Při neplatném výběru textu vypíše:

```text
invalid input, terminating the program..
```

## Co aplikace analyzuje

Po výběru textu program vypíše:

1. počet slov,
2. počet slov začínajících velkým písmenem,
3. počet slov psaných velkými písmeny,
4. počet slov psaných malými písmeny,
5. počet číselných řetězců,
6. součet všech číselných řetězců,
7. histogram četnosti různých délek slov.

Za slovo se počítá řetězec oddělený mezerami. Před vyhodnocením se z okrajů
slova ořezávají běžné interpunkční znaky `.,:;!?"'()[]{}`, takže se správně
zpracují i hodnoty jako `valley.` nebo `Railroad,`.

## Ukázka běhu

```text
username:bob
password:123
----------------------------------------
Welcome to the app, bob
We have 3 texts to be analyzed.
----------------------------------------
Enter a number btw. 1 and 3 to select: 1
----------------------------------------
There are 54 words in the selected text.
There are 11 titlecase words.
There are 1 uppercase words.
There are 38 lowercase words.
There are 4 numeric strings.
The sum of all the numbers 8540
----------------------------------------
LEN| OCCURRENCES         |NR.
----------------------------------------
  1| *                   |1
  2| **********          |10
  3| *****               |5
  4| ***********         |11
  5| ************        |12
  6| ***                 |3
  7| ****                |4
  8| *****               |5
  9| *                   |1
 10| *                   |1
 11| *                   |1
```

## Struktura řešení

`main.py` je rozdělený do několika malých funkcí:

- `clean_word(word)` – odstraní interpunkci z okrajů slova,
- `analyze_text(text)` – vrátí statistiky textu jako `dict`,
- `print_histogram(lengths)` – vypíše jednoduchý sloupcový graf,
- `main()` – obstará vstupy uživatele, validaci a výpis výsledků.

## Omezení zadání

- zdrojový kód aplikace zůstává v `main.py`,
- `1/main.py` má 116 řádků, takže splňuje limit max 150 řádků,
- řešení počítá s libovolným počtem textů podle obsahu `TEXTS`.

## Ověření

Automatické regresní ověření pro tuto složku je v kořenovém souboru
`tests/test_project_1_main.py`.

```bash
cd /root/projekty/powerbi
pytest tests/test_project_1_main.py -q
```
