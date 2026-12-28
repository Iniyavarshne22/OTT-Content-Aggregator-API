
from types import SimpleNamespace

from app.models.title import Title
from app.models.platform import Platform
from app.services import title_platform_service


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


def test_add_platform_success_service():
    platform = SimpleNamespace(
        id=1, name="Netflix", website="https://netflix.com"
    )
    title = SimpleNamespace(id=1, platforms=[])

    db = FakeDB({Title: title, Platform: platform})

    status, result = title_platform_service.add_platform_to_title(db, 1, 1)

    assert status == "success"
    assert result is platform
    assert platform in title.platforms
    assert db.commits == 1
    assert db.refreshes == 1


def test_add_platform_title_not_found_service():
    db = FakeDB({Title: None})

    status, platform = title_platform_service.add_platform_to_title(
        db, 999, 1
    )

    assert status == "title_not_found"
    assert platform is None


def test_add_platform_not_found_service():
    title = SimpleNamespace(id=1, platforms=[])
    db = FakeDB({Title: title, Platform: None})

    status, platform = title_platform_service.add_platform_to_title(
        db, 1, 999
    )

    assert status == "platform_not_found"
    assert platform is None


def test_add_duplicate_platform_service():
    platform = SimpleNamespace(id=1, name="Netflix")
    title = SimpleNamespace(id=1, platforms=[platform])

    db = FakeDB({Title: title, Platform: platform})

    status, result = title_platform_service.add_platform_to_title(
        db, 1, 1
    )

    assert status == "already_associated"
    assert result is None
    assert db.commits == 0


def test_get_title_platforms_service():
    platforms = [
        SimpleNamespace(id=1, name="Netflix"),
        SimpleNamespace(id=2, name="Prime Video")
    ]
    title = SimpleNamespace(id=1, platforms=platforms)

    db = FakeDB({Title: title})

    result = title_platform_service.get_title_platforms(db, 1)

    assert result == platforms
    assert len(result) == 2


def test_get_title_platforms_title_not_found_service():
    db = FakeDB({Title: None})

    result = title_platform_service.get_title_platforms(db, 999)

    assert result is None


def test_remove_platform_success_service():
    platform = SimpleNamespace(id=1, name="Netflix")
    title = SimpleNamespace(id=1, platforms=[platform])

    db = FakeDB({Title: title, Platform: platform})

    result = title_platform_service.remove_platform_from_title(db, 1, 1)

    assert result == "success"
    assert platform not in title.platforms
    assert db.commits == 1


def test_remove_platform_title_not_found_service():
    db = FakeDB({Title: None})

    result = title_platform_service.remove_platform_from_title(
        db, 999, 1
    )

    assert result == "title_not_found"


def test_remove_platform_not_found_service():
    title = SimpleNamespace(id=1, platforms=[])
    db = FakeDB({Title: title, Platform: None})

    result = title_platform_service.remove_platform_from_title(
        db, 1, 999
    )

    assert result == "platform_not_found"


def test_remove_platform_not_associated_service():
    platform = SimpleNamespace(id=1, name="Netflix")
    title = SimpleNamespace(id=1, platforms=[])

    db = FakeDB({Title: title, Platform: platform})

    result = title_platform_service.remove_platform_from_title(
        db, 1, 1
    )

    assert result == "not_associated"
    assert db.commits == 0
