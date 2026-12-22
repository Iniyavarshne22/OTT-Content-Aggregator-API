
from types import SimpleNamespace

from app.models.title import Title
from app.models.genre import Genre
from app.services import title_genre_service


class FakeQuery:
    def __init__(self, result):
        self.result = result

    def filter(self, *args):
        return self

    def first(self):
        return self.result


class FakeDB:
    def __init__(self, results):
        self.results = results
        self.commits = 0
        self.refreshes = 0

    def query(self, model):
        return FakeQuery(self.results.get(model))

    def commit(self):
        self.commits += 1

    def refresh(self, obj):
        self.refreshes += 1


def test_add_genre_success_service():
    genre = SimpleNamespace(id=1, name="Action")
    title = SimpleNamespace(id=1, genres=[])

    db = FakeDB({Title: title, Genre: genre})

    status, result = title_genre_service.add_genre_to_title(db, 1, 1)

    assert status == "success"
    assert result is genre
    assert genre in title.genres
    assert db.commits == 1
    assert db.refreshes == 1


def test_add_genre_title_not_found_service():
    db = FakeDB({Title: None})

    status, genre = title_genre_service.add_genre_to_title(db, 999, 1)

    assert status == "title_not_found"
    assert genre is None


def test_add_genre_not_found_service():
    title = SimpleNamespace(id=1, genres=[])
    db = FakeDB({Title: title, Genre: None})

    status, genre = title_genre_service.add_genre_to_title(db, 1, 999)

    assert status == "genre_not_found"
    assert genre is None


def test_add_duplicate_genre_service():
    genre = SimpleNamespace(id=1, name="Action")
    title = SimpleNamespace(id=1, genres=[genre])

    db = FakeDB({Title: title, Genre: genre})

    status, result = title_genre_service.add_genre_to_title(db, 1, 1)

    assert status == "already_associated"
    assert result is None
    assert db.commits == 0


def test_get_title_genres_service():
    genres = [
        SimpleNamespace(id=1, name="Action"),
        SimpleNamespace(id=2, name="Comedy")
    ]
    title = SimpleNamespace(id=1, genres=genres)

    db = FakeDB({Title: title})

    result = title_genre_service.get_title_genres(db, 1)

    assert result == genres
    assert len(result) == 2


def test_get_title_genres_title_not_found_service():
    db = FakeDB({Title: None})

    result = title_genre_service.get_title_genres(db, 999)

    assert result is None


def test_remove_genre_success_service():
    genre = SimpleNamespace(id=1, name="Action")
    title = SimpleNamespace(id=1, genres=[genre])

    db = FakeDB({Title: title, Genre: genre})

    result = title_genre_service.remove_genre_from_title(db, 1, 1)

    assert result == "success"
    assert genre not in title.genres
    assert db.commits == 1


def test_remove_genre_title_not_found_service():
    db = FakeDB({Title: None})

    result = title_genre_service.remove_genre_from_title(db, 999, 1)

    assert result == "title_not_found"


def test_remove_genre_not_found_service():
    title = SimpleNamespace(id=1, genres=[])
    db = FakeDB({Title: title, Genre: None})

    result = title_genre_service.remove_genre_from_title(db, 1, 999)

    assert result == "genre_not_found"


def test_remove_genre_not_associated_service():
    genre = SimpleNamespace(id=1, name="Action")
    title = SimpleNamespace(id=1, genres=[])

    db = FakeDB({Title: title, Genre: genre})

    result = title_genre_service.remove_genre_from_title(db, 1, 1)

    assert result == "not_associated"
    assert db.commits == 0
