from stemmer import stem_word


def test_english_running():
    assert stem_word("running", "english") == "run"


def test_english_flies():
    assert stem_word("flies", "english") == "fli"


def test_spanish_corriendo():
    assert stem_word("corriendo", "spanish") == "corr"


def test_french_manger():
    assert stem_word("manger", "french") == "mang"


def test_german_laufen():
    assert stem_word("laufen", "german") == "lauf"
