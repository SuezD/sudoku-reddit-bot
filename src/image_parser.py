# from PIL import Image
import os
import requests


def extract_grid_from_image(image_path):
    """
    Extract a Sudoku grid from an image file.
    This is a stub. Replace with actual OCR and parsing logic.
    """
    print(f"Parsing image: {image_path}")
    # TODO: Implement actual OCR and grid extraction
    return [[None for _ in range(9)] for _ in range(9)]


def download_image_from_post(post, download_dir="/tmp"):
    """
    Download the first image from a Reddit post to a local file.
    Returns the file path or None if no image found.
    """
    url = getattr(post, "url", None)
    if url and (
        url.endswith(".jpg")
        or url.endswith(".png")
        or url.endswith(".jpeg")
    ):
        os.makedirs(download_dir, exist_ok=True)
        file_path = os.path.join(download_dir, f"{post.id}.jpg")
        try:
            r = requests.get(url, timeout=10)
            r.raise_for_status()
            with open(file_path, "wb") as f:
                f.write(r.content)
            return file_path
        except Exception as e:
            print(f"Failed to download image: {e}")
            return None
    return None
