from unittest.mock import MagicMock, patch
from src.reddit_client import get_new_help_posts, post_comment


def test_get_new_help_posts_returns_list():
    with patch("src.reddit_client.get_reddit_instance") as mock_instance:
        mock_reddit = MagicMock()
        mock_subreddit = MagicMock()
        mock_post = MagicMock()
        mock_post.link_flair_text = "Request Puzzle Help"
        mock_post.stickied = False
        mock_subreddit.new.return_value = [mock_post]
        mock_reddit.subreddit.return_value = mock_subreddit
        mock_instance.return_value = mock_reddit
        posts = get_new_help_posts()
        assert isinstance(posts, list)
        assert posts[0].link_flair_text == "Request Puzzle Help"


def test_post_comment_success():
    post = MagicMock()
    post_comment(post, "test message")
    post.reply.assert_called_once_with("test message")


def test_post_comment_failure():
    post = MagicMock()
    post.reply.side_effect = Exception("fail")
    post_comment(post, "test message")
