import os
import json
from reddit_client import get_new_help_posts, post_comment
from image_parser import extract_grid_from_image, download_image_from_post
from sudoku_helper import is_valid, has_one_solution, next_step


def get_seen_posts_file():
    return os.getenv(
      "SEEN_POSTS_FILE",
      os.path.join(
        os.path.dirname(__file__),
        "..",
        "data",
        "seen_posts.json"
      ),
    )


def load_seen_posts():
    SEEN_POSTS_FILE = get_seen_posts_file()
    if os.path.exists(SEEN_POSTS_FILE):
        with open(SEEN_POSTS_FILE, "r") as f:
            return json.load(f)
    return {}


def save_seen_posts(seen_posts):
    SEEN_POSTS_FILE = get_seen_posts_file()
    with open(SEEN_POSTS_FILE, "w") as f:
        json.dump(seen_posts, f, indent=2)


def main():
    print("Checking for new help posts...")
    seen_posts = load_seen_posts()
    posts = get_new_help_posts()
    for post in posts:
        if post.id in seen_posts:
            continue

        print(f"Found post: {post.title} (id: {post.id})")
        msg = ""
        commented = False

        image_path = download_image_from_post(post)
        if not image_path:
            print("No image found, skipping.")
            msg = "No image found in the post."
            seen_posts[post.id] = {"msg": msg, "commented": False}
            continue

        grid = extract_grid_from_image(image_path)
        grid = [[cell if cell != 0 else None for cell in row] for row in grid]

        if not is_valid(grid):
            print("Puzzle is invalid.")
            msg = "The puzzle appears to be invalid."
            post_comment(post, msg)
            commented = True
        elif not has_one_solution(grid):
            print("Puzzle does not have a unique solution.")
            msg = "The puzzle does not have a unique solution."
            post_comment(post, msg)
            commented = True
        else:
            step = next_step(grid)
            if step:
                msg = f"Next logical step: {step}"
                print(msg)
                post_comment(post, msg)
                commented = True
            else:
                msg = "No next logical step could be determined."
                print("No next step found.")
                commented = False
        seen_posts[post.id] = {"msg": msg, "commented": commented}
        save_seen_posts(seen_posts)


if __name__ == "__main__":
    main()
