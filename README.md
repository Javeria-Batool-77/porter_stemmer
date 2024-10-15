# Multilingual Porter/Snowball Stemmer

A small Python tool that stems word lists in English, Spanish, French, and
German — reducing each word to its root form (e.g. `running` → `run`) using
NLTK's Porter stemmer for English and Snowball stemmers for the other
languages.

## Setup

```bash
pip install -r requirements.txt
```

## Usage

### Interactive mode

```bash
python main.py
```

Pick a language from the menu; it stems `data/Input<Language>.txt` and
writes `Output<Language>.txt` in the current directory.

### Non-interactive mode

```bash
python main.py --language english
python main.py --language spanish --input data/InputSpanish.txt --output result.txt
```

### Example

Input (`data/InputEnglish.txt`, excerpt):
```
Electrocardiogram
Dermatoglyphics
Pronunciation
```

Output:
```
Electrocardiogram -> electrocardiogram
Dermatoglyphics -> dermatoglyph
Pronunciation -> pronunci
```

## Running the tests

```bash
pip install pytest
pytest
```

## Project layout

```
stemmer.py     Core stemming logic (stem_word, process_file)
main.py        CLI entry point — interactive menu or --language flag
data/          Sample word lists for each supported language
tests/         Unit tests for the stemming core
```

## Notes on the original version

This started as a university NLP assignment. Compared to that version:
- The interactive menu had a real bug — picking "5. Quit" from the printed
  menu didn't actually quit (only typing the word "quit" did), and answering
  "n" to "process another file?" looped back to the menu instead of exiting.
  Both are fixed.
- Output originally only showed the stemmed word; it now shows
  `original -> stemmed` so the transformation is easy to read.
- Added a non-interactive `--language` flag so it can be scripted or tested
  without typing into a prompt, plus a small unit test suite.

## Possible future improvements

- **Batch mode for all languages at once**, writing one combined report.
- **Configurable stemmer choice** — e.g. compare Porter vs. Snowball vs. a
  lemmatizer for English on the same word list.
- **CSV/JSON output** in addition to plain text, for easier downstream use.
- **A larger, curated word list per language** with expected stems, to catch
  regressions if the underlying NLTK version changes its stemming rules.

## Author

Javeria Batool
