from validators import is_valid_title


# --- Normal case ---

def test_normal_title_is_valid():
    assert is_valid_title("My First Blog Post")


# --- Empty / blank titles ---

def test_empty_title_is_invalid():
    assert not is_valid_title("")


def test_title_of_only_spaces_is_invalid():
    assert not is_valid_title("     ")


# --- Length boundaries (maximum 200 characters, 200 allowed) ---

def test_title_of_199_characters_is_valid():
    title = "a" * 199
    assert len(title) == 199
    assert is_valid_title(title)


def test_title_of_200_characters_is_valid():
    title = "a" * 200
    assert len(title) == 200
    assert is_valid_title(title)


def test_title_of_201_characters_is_invalid():
    title = "a" * 201
    assert len(title) == 201
    assert not is_valid_title(title)
