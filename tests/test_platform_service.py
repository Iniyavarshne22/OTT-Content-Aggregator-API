
from app.models.platform import Platform
from app.services import platform_service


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


def test_create_platform_service():
    db = FakeDB()

    result = platform_service.create_platform(
        db, "Netflix", "https://netflix.com"
    )

    assert result.name == "Netflix"
    assert result.website == "https://netflix.com"
    assert db.added is result
    assert db.commits == 1
    assert db.refreshes == 1


def test_create_platform_without_website():
    db = FakeDB()

    result = platform_service.create_platform(db, "Netflix")

    assert result.name == "Netflix"
    assert result.website is None


def test_get_all_platforms_service():
    db = FakeDB()
    platforms = [
        Platform(id=1, name="Netflix", website="https://netflix.com"),
        Platform(id=2, name="Prime Video", website="https://primevideo.com")
    ]
    db.query_results = platforms

    result = platform_service.get_platforms(db)

    assert len(result) == 2
    assert result[0].name == "Netflix"


def test_get_platform_by_id_service():
    db = FakeDB()
    platform = Platform(id=1, name="Netflix", website="https://netflix.com")
    db.query_result = platform

    result = platform_service.get_platform(db, 1)

    assert result is platform
    assert result.id == 1


def test_get_platform_not_found_service():
    db = FakeDB()

    result = platform_service.get_platform(db, 999)

    assert result is None


def test_update_platform_service():
    db = FakeDB()
    platform = Platform(id=1, name="Netflix", website="https://netflix.com")
    db.query_result = platform

    result = platform_service.update_platform(
        db, 1, "Prime Video", "https://primevideo.com"
    )

    assert result.name == "Prime Video"
    assert result.website == "https://primevideo.com"
    assert db.commits == 1
    assert db.refreshes == 1


def test_update_platform_not_found_service():
    db = FakeDB()

    result = platform_service.update_platform(
        db, 999, "Prime Video", "https://primevideo.com"
    )

    assert result is None
    assert db.commits == 0


def test_delete_platform_service():
    db = FakeDB()
    platform = Platform(id=1, name="Netflix", website="https://netflix.com")
    db.query_result = platform

    result = platform_service.delete_platform(db, 1)

    assert result is platform
    assert db.deleted is platform
    assert db.commits == 1


def test_delete_platform_not_found_service():
    db = FakeDB()

    result = platform_service.delete_platform(db, 999)

    assert result is None
    assert db.deleted is None
    assert db.commits == 0
