from backend.app import translations
from backend.app.vocabulary import DEFAULT_VOCAB, parse_vocab


def test_default_vocab_has_no_duplicates():
    words = [en for en, _ in DEFAULT_VOCAB]
    assert len(words) == len(set(words)) and len(words) > 50


def test_parse_custom_vocab():
    assert parse_vocab("hat:шляпа, frame , ") == [("hat", "шляпа"), ("frame", "Frame")]


def test_empty_vocab_means_default():
    assert parse_vocab("  ") == list(DEFAULT_VOCAB)


def test_label_ru_falls_back():
    translations.EXTRA_RU["accordion"] = "Аккордеон"
    assert translations.label_ru("dog") == "Собака"
    assert translations.label_ru("accordion") == "Аккордеон"
    assert translations.label_ru("unknown thing") == "Unknown thing"