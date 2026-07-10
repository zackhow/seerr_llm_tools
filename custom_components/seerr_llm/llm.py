"""LLM tools for TMDB search and Seerr requests."""
from __future__ import annotations

from typing import TYPE_CHECKING

from homeassistant.helpers import llm

from .const import CONF_API_PROMPT, CONF_DEF_API_PROMPT, DOMAIN
from .tools import RequestMovie, RequestTvShow, SearchMovie, SearchTvShow

if TYPE_CHECKING:
    from homeassistant.config_entries import ConfigEntry
    from homeassistant.core import HomeAssistant


class SeerrLlmAPI(llm.API):
    """LLM API that exposes TMDB search and Seerr request tools."""

    id = DOMAIN
    name = "Seerr LLM Tools"

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        super().__init__(hass=hass, id=f"{DOMAIN}-{entry.entry_id}", name=entry.title)
        self._entry = entry

    async def async_get_api_instance(
        self, llm_context: llm.LLMContext,
    ) -> llm.APIInstance:
        return llm.APIInstance(
            api=self,
            api_prompt=self._entry.data.get(CONF_API_PROMPT, CONF_DEF_API_PROMPT),
            llm_context=llm_context,
            tools=[
                SearchMovie(),
                SearchTvShow(),
                RequestMovie(),
                RequestTvShow(),
            ],
        )
