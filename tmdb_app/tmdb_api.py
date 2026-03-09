import requests
from typing import Dict, Any, List, Optional

BASE_URL = "https://api.themoviedb.org/3/movie"
ENDPOINTS = {
    "playing": "now_playing",
    "popular": "popular",
    "top": "top_rated",
    "upcoming": "upcoming"
}

class TMDBApiError(Exception):
    """Custom exception for TMDB API errors."""
    pass

def fetch_movies(api_key: str, movie_type: str, language: str = "en-US", page: int = 1) -> List[Dict[str, Any]]:
    """
    Fetch movies from TMDB API by type.

    Args:
        api_key (str): TMDB API key.
        movie_type (str): Type of movies to fetch ('playing', 'popular', 'top', 'upcoming').
        language (str): Language code for results.
        page (int): Page number for pagination.

    Returns:
        List[Dict[str, Any]]: List of movies.

    Raises:
        TMDBApiError: If the API request fails or returns an error.
    """
    endpoint = ENDPOINTS.get(movie_type)
    if not endpoint:
        raise ValueError(f"Invalid movie type: {movie_type}")

    url = f"{BASE_URL}/{endpoint}"
    params = {
        "api_key": api_key,
        "language": language,
        "page": page
    }
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        if "results" not in data:
            raise TMDBApiError("No results found in API response.")
        return data["results"]
    except requests.RequestException as e:
        raise TMDBApiError(f"Request failed: {e}")
    except ValueError as e:
        raise TMDBApiError(f"Invalid response: {e}")
