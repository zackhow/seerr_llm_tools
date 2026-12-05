"""LLM tools for searching movies."""
from __future__ import annotations

from typing import TYPE_CHECKING, Any

import probatio
from homeassistant.helpers import aiohttp_client, llm

from custom_components.seerr_llm.api_client import get_movie_cast, tmdb_search
from custom_components.seerr_llm.const import DOMAIN, SeerrLlmConfigEntryData
from custom_components.seerr_llm.exceptions import NoResultsError, TmdbApiError

if TYPE_CHECKING:
    from homeassistant.core import HomeAssistant


def _get_runtime_data(hass: HomeAssistant) -> SeerrLlmConfigEntryData:
    """Get runtime data from the config entry."""
    entries = hass.config_entries.async_entries(DOMAIN)
    entry = entries[0]
    return entry.runtime_data  # type: ignore[no-any-return]


class SearchMovie(llm.Tool):
    """Search for a movie by title."""

    name = "SearchMovie"
    integration = DOMAIN
    description = "Search for a movie by title and return up to 5 matching results with details including TMDB IDs."
    parameters = probatio.Schema({
        probatio.Required("query"): str,
    })

    async def async_call(
        self,
        hass: HomeAssistant,
        tool_input: llm.ToolInput,
        llm_context: llm.LLMContext,
    ) -> llm.ToolResult:
        config = _get_runtime_data(hass)
        session = aiohttp_client.async_get_clientsession(hass)
        query = tool_input.tool_args["query"]

        try:
            results = await tmdb_search(
                session, config.tmdb_api_key, "search/movie", query, limit=5,
            )
        except NoResultsError as err:
            return llm.ToolResult(data={"error": str(err)}, error=True)
        except TmdbApiError as err:
            return llm.ToolResult(data={"error": str(err)}, error=True)

        search_results: list[Any] = []
        for result in results:
            release_date = result.get("release_date", "")
            year = release_date[:4] if release_date else "Unknown"

            cast = await get_movie_cast(
                session, config.tmdb_api_key, result.get("id", 0),
            )

            search_results.append({
                "title": result.get("title", "Unknown"),
                "year": year,
                "overview": result.get("overview", "No overview available."),
                "rating": round(result.get("vote_average", 0), 1) if result.get("vote_average") else "N/A",
                "cast": cast,
                "type": "movie",
                "tmdb_id": result.get("id"),
            })

        return llm.ToolResult(data={"results": search_results})
