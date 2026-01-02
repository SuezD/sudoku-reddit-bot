from src import main

SEEN_FILE = "data/seen_posts.local.json"


def test_main_load_and_save_seen_posts(monkeypatch):
    monkeypatch.setenv("SEEN_POSTS_FILE", str(SEEN_FILE))
    test_data = {
        "abc": {"msg": "test", "commented": True},
        "def": {"msg": "test2", "commented": False},
    }
    main.save_seen_posts(test_data)
    loaded = main.load_seen_posts()
    assert "abc" in loaded and "def" in loaded
