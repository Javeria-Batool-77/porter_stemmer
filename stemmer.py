"""Core multilingual stemming logic."""

from nltk.stem import PorterStemmer, SnowballStemmer

LANGUAGE_STEMMERS = {
    "english": PorterStemmer(),
    "spanish": SnowballStemmer("spanish"),
    "french": SnowballStemmer("french"),
    "german": SnowballStemmer("german"),
}


def stem_word(word: str, language: str) -> str:
    """Return the stem of a single word for the given language."""
    stemmer = LANGUAGE_STEMMERS[language]
    return stemmer.stem(word)


def process_file(language: str, input_file: str, output_file: str) -> None:
    """Stem every word in input_file and write the results to output_file."""
    try:
        with open(input_file, "r") as infile, open(output_file, "w") as outfile:
            for line in infile:
                word = line.rstrip("\n")
                if not word:
                    continue
                stemmed = stem_word(word, language)
                outfile.write(f"{word} -> {stemmed}\n")
        print(f"Stemmed words written to {output_file}")
    except FileNotFoundError:
        print(f"Error: File {input_file} not found.")
