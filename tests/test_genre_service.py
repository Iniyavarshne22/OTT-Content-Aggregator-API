
from app.models.genre import Genre
from app.services import genre_service


class FakeQuery:
    def __init__(self, result=None, results=None):
        self.result = result
        self.results = results or []

    def filter(self, *args):
        return self

    def first(self):
        return self.result

    def all(self):
        return self.results


class FakeDB:
    def __init__(self):
        self.query_result = None
        self.query_results = []
        self.added = None
        self.deleted = None
        self.commits = 0
        self.refreshes = 0

    def query(self, model):
        return FakeQuery(self.query_result, self.query_results)

    def add(self, obj):
        self.added = obj

    def delete(self, obj):
        self.deleted = obj

    def commit(self):
        self.commits += 1

    def refresh(self, obj):
        self.refreshes += 1
        if obj.id is None:
            obj.id = 1


def test_create_genre_service():
    db = FakeDB()

    result = genre_service.create_genre(db, "Action")

    assert result.name == "Action"
    assert db.added is result
    assert db.commits == 1
    assert db.refreshes == 1


def test_get_all_genres_service():
    db = FakeDB()
    genres = [
        Genre(id=1, name="Action"),
        Genre(id=2, name="Comedy")
    ]
    db.query_results = genres

    result = genre_service.get_genres(db)

    assert len(result) == 2
    assert result[0].name == "Action"


def test_get_genre_by_id_service():
    db = FakeDB()
    genre = Genre(id=1, name="Action")
    db.query_result = genre

    result = genre_service.get_genre(db, 1)

    assert result is genre
    assert result.id == 1


def test_get_genre_not_found_service():
    db = FakeDB()

    result = genre_service.get_genre(db, 999)

    assert result is None


def test_update_genre_service():
    db = FakeDB()
    genre = Genre(id=1, name="Action")
    db.query_result = genre

    result = genre_service.update_genre(db, 1, "Comedy")

    assert result.name == "Comedy"
    assert db.commits == 1
    assert db.refreshes == 1


def test_update_genre_not_found_service():
    db = FakeDB()

    result = genre_service.update_genre(db, 999, "Comedy")

    assert result is None
    assert db.commits == 0


def test_delete_genre_service():
    db = FakeDB()
    genre = Genre(id=1, name="Action")
    db.query_result = genre

    result = genre_service.delete_genre(db, 1)

    assert result is genre
    assert db.deleted is genre
    assert db.commits == 1


def test_delete_genre_not_found_service():
    db = FakeDB()

    result = genre_service.delete_genre(db, 999)

    assert result is None
    assert db.deleted is None
    assert db.commits == 0
