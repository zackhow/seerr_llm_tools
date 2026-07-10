"""Constants for Seerr LLM integration."""
from __future__ import annotations

from dataclasses import dataclass

DOMAIN = "seerr_llm"

CONF_DEF_TMDB_API_KEY="eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiJiYjc1Nzc2NTc4NmFjMTQ1OWM0YjE4OWNjZGRiNzUyMCIsIm5iZiI6MTc4MTk5ODI3Mi40NTgsInN1YiI6IjZhMzcyMmMwZjkzMGQ1ZWY5NTIzYmVhZiIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ.ChQ_p15G7v83jj8RYAMpwt7H0jam-8qzVz02-GJh2ko"
CONF_TMDB_API_KEY = "tmdb_api_key"
CONF_SEERR_URL = "seerr_url"
CONF_SEERR_API_KEY = "seerr_api_key"
CONF_API_PROMPT = "api_prompt"

CONF_DEF_API_PROMPT = (
    "When a user requests to download a movie, use SearchMovie to look up media details.\n"
    "When a user requests a TV show, use SearchTvShow to look up details.\n"
    "SearchMovie and SearchTvShow returns up to 5 matching results. Present only the first result to the user "
    "before taking further action.\n"
    "Repeat back the release year and the main cast for clarity.\n"
    "Require confirmation they want to download the media after presenting info.\n"
    "If they reject the confirmation. Tell the user you need more info to narrow the\n"
    "request, such as release year or a cast member.\n"
    "For movies, use RequestMovie with the tmdb_id from the search result.\n"
    "For TV shows, use RequestTvShow with the tmdb_id. By default, request all seasons"
    "unless the user specifies particular seasons.\n"
    "RequestMovie and RequestTvShow may return status 'already_available' if the media "
    "is already in the library, or 'already_requested' if it has been requested before.\n"
    "Handle these gracefully by informing the user of the current status."
)

TMDB_BASE_URL = "https://api.themoviedb.org/3"

SEERR_MEDIA_STATUS_AVAILABLE = 5
SEERR_REQUEST_STATUS_DECLINED = 3


@dataclass(frozen=True, kw_only=True)
class SeerrLlmConfigEntryData:
    """Runtime data for Seerr LLM config entry."""

    tmdb_api_key: str
    seerr_url: str
    seerr_api_key: str
    api_prompt: str
