import argparse
import os
import sys
from typing import Optional

from .tmdb_api import fetch_movies, TMDBApiError
from .utils import format_movie

def main() -> None:
    """
    Entry point for the TMDB CLI application.
    Parses command line arguments and displays movies.
    """
    parser = argparse.ArgumentParser(
        description="Fetch and display movies from The Movie Database (TMDB)."
    )
    parser.add_argument(
        "--type",
        choices=["playing", "popular", "top", "upcoming"],
        required=True,
        help="Type of movies to display."
    )
    parser.add_argument(
        "--api-key",
        type=str,
        default=os.environ.get("TMDB_API_KEY"),
        help="TMDB API key. Can also be set as TMDB_API_KEY environment variable."
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=5,
        help="Number of movies to display (default: 5)."
    )
    args = parser.parse_args()

    if not args.api_key:
        print("Error: TMDB API key is required. Use --api-key or set TMDB_API_KEY environment variable.")
        sys.exit(1)

    try:
        movies = fetch_movies(args.api_key, args.type)
        for movie in movies[:args.limit]:
            print(format_movie(movie))
    except TMDBApiError as e:
        print(f"API Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
