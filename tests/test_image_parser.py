import os
import tempfile
from unittest.mock import MagicMock, patch
from src.image_parser import download_image_from_post, extract_grid_from_image


def test_extract_grid_from_image_returns_grid():
    grid = extract_grid_from_image("fake_path.jpg")
    assert isinstance(grid, list)
    assert len(grid) == 9
    assert all(len(row) == 9 for row in grid)


def test_download_image_from_post_success():
    with patch("requests.get") as mock_get:
        mock_response = MagicMock()
        mock_response.content = b"data"
        mock_response.raise_for_status = lambda: None
        mock_get.return_value = mock_response
        post = MagicMock()
        post.url = "http://example.com/test.jpg"
        post.id = "post123"
        with tempfile.TemporaryDirectory() as tmpdir:
            path = download_image_from_post(post, download_dir=tmpdir)
            assert path is not None
            assert os.path.exists(path)


def test_download_image_from_post_no_image():
    post = MagicMock()
    post.url = "http://example.com/test.txt"
    assert download_image_from_post(post) is None
