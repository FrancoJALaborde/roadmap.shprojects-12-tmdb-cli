from typing import Dict, Any

def format_movie(movie: Dict[str, Any]) -> str:
    """
    Format a movie dictionary into a readable string.

    Args:
        movie (Dict[str, Any]): Movie data.

    Returns:
        str: Formatted movie string.
    """
    title = movie.get("title", "Unknown Title")
    release_date = movie.get("release_date", "Unknown Date")
    rating = movie.get("vote_average", "N/A")
    overview = movie.get("overview", "No overview available.")
    return (
        f"Title: {title}\n"
        f"Release Date: {release_date}\n"
        f"Rating: {rating}\n"
        f"Overview: {overview}\n"
        f"{'-'*40}"
    )
