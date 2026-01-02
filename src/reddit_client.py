import os
import praw


def get_reddit_instance():
    reddit = praw.Reddit(
        client_id=os.getenv("REDDIT_CLIENT_ID"),
        client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
        user_agent=os.getenv("REDDIT_USER_AGENT"),
        username=os.getenv("REDDIT_USERNAME"),
        password=os.getenv("REDDIT_PASSWORD"),
    )
    return reddit


def get_new_help_posts(
    subreddit_name="sudoku",
    flair_text="Request Puzzle Help"
):
    reddit = get_reddit_instance()
    subreddit = reddit.subreddit(subreddit_name)
    return [
        post
        for post in subreddit.new(limit=10)
        if post.link_flair_text == flair_text and not post.stickied
    ]


def post_comment(post, message):
    try:
        post.reply(message)
        print(f"Commented on post {post.id}")
    except Exception as e:
        print(f"Failed to comment on post {post.id}: {e}")
