import pytest
import json
from build_sentences import (get_seven_letter_word, parse_json_from_file, choose_sentence_structure,
                              get_pronoun, get_article, get_word, fix_agreement, build_sentence, structures)

def test_get_seven_letter_word(mocker):
    # Mock input to return a word with at least 7 letters
    mock_input = mocker.patch(
        "builtins.input",
        return_value="testing"
    )

    result = get_seven_letter_word()

    assert result == "TESTING"
    mock_input.assert_called_once_with(
        "Please enter a word with at least 7 letters: "
    )

    # Test that a ValueError is raised for a word with fewer than 7 letters
    mock_input.reset_mock(return_value=True)
    mock_input.return_value = "short"

    with pytest.raises(ValueError):
        get_seven_letter_word()


def test_parse_json_from_file(tmp_path):
    # Create a temporary JSON file
    test_data = {"name": "John", "age": 25}

    file_path = tmp_path / "test.json"

    with open(file_path, "w") as file:
        json.dump(test_data, file)

    # Call the function under test
    result = parse_json_from_file(file_path)

    # Assert the returned data
    assert result == test_data


def test_choose_sentence_structure(mocker):
    # Mock random.choice to return a known sentence structure
    mock_choice = mocker.patch(
        "build_sentences.random.choice",
        return_value=structures[0]
    )

    result = choose_sentence_structure()

    assert result == structures[0]
    mock_choice.assert_called_once_with(structures)


def test_get_pronoun(mocker):
    # Mock random.choice to return a specific pronoun
    mock_choice = mocker.patch(
        "build_sentences.random.choice",
        return_value="he"
    )

    result = get_pronoun()

    assert result == "he"
    mock_choice.assert_called_once_with(
        ["he", "she", "they", "I", "we"]
    )


def test_get_article(mocker):
    # Mock random.choice to return a specific article
    mock_choice = mocker.patch(
        "build_sentences.random.choice",
        return_value="the"
    )

    result = get_article()

    assert result == "the"
    mock_choice.assert_called_once_with(["a", "the"])


def test_get_word():
    # Test that the letter A selects the first item
    speech_part = ["apple", "banana", "cherry", "date"]

    assert get_word("A", speech_part) == "apple"

    # Test that the letter C selects the third item
    assert get_word("C", speech_part) == "cherry"


def test_fix_agreement():
    # Test pronoun and article agreement
    sentence = [
        "she", "quickly", "walk", "a", "red", "orange"
    ]

    fix_agreement(sentence)

    assert sentence[2] == "walks"
    assert sentence[3] == "an"

    # Test that 'the' at the beginning of a sentence
    # causes the verb to receive an 's'
    sentence = ["the", "small", "dog", "quickly", "run"]

    fix_agreement(sentence)

    assert sentence[4] == "runs"


def test_build_sentence(mocker):
    # Mock the pronoun and article functions
    mocker.patch(
        "build_sentences.get_pronoun",
        return_value="he"
    )

    mocker.patch(
        "build_sentences.get_article",
        side_effect=["a", "a"]
    )

    # Provide test data for each part of speech
    data = {
        "adjectives": [
            "happy", "beautiful", "old", "clever",
            "friendly", "small", "young"
        ],
        "nouns": [
            "apple", "boy", "cat", "orange",
            "river", "house", "banana"
        ],
        "verbs": [
            "dance", "run", "jump", "walk",
            "sing", "play", "swim"
        ],
        "adverbs": [
            "quickly", "slowly", "carefully", "quietly",
            "happily", "easily", "softly"
        ],
        "prepositions": [
            "above", "below", "beside", "behind",
            "through", "under", "across"
        ]
    }

    # Use a structure that exercises all sentence-building branches
    structure = [
        "PRO", "ADV", "VERB", "ART", "ADJ",
        "NOUN", "PREP", "ART", "ADJ", "NOUN"
    ]

    result = build_sentence("ABCDEFG", structure, data)

    # Assert the generated sentence
    assert result == (
    "He quickly runs an old orange through a small banana"
)
