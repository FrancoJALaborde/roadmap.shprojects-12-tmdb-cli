import os
import pytest
from tmdb_app.tmdb_api import fetch_movies, TMDBApiError

@pytest.mark.skipif(
    not os.environ.get("TMDB_API_KEY"),
    reason="TMDB_API_KEY environment variable not set."
)
def test_fetch_movies_success():
    """Test fetching popular movies returns a non-empty list."""
    api_key = os.environ["TMDB_API_KEY"]
    movies = fetch_movies(api_key, "popular")
    assert isinstance(movies, list)
    assert len(movies) > 0

def test_fetch_movies_invalid_type():
    """Test that an invalid movie type raises ValueError."""
    with pytest.raises(ValueError):
        fetch_movies("fake_key", "invalid_type")

def test_fetch_movies_invalid_key():
    """Test that an invalid API key raises TMDBApiError."""
    with pytest.raises(TMDBApiError):
        fetch_movies("invalid_key", "popular")
