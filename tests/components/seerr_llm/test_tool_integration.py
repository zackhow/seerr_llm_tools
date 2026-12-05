"""Tests that LLM tools declare the integration that provides them."""
from __future__ import annotations

import pytest
from homeassistant.helpers import llm

from custom_components.seerr_llm.const import DOMAIN
from custom_components.seerr_llm.tools import RequestMovie, RequestTvShow, SearchMovie, SearchTvShow


@pytest.mark.parametrize(
    ("tool", "expected_name"),
    [
        (SearchMovie, "SearchMovie"),
        (SearchTvShow, "SearchTvShow"),
        (RequestMovie, "RequestMovie"),
        (RequestTvShow, "RequestTvShow"),
    ],
)
def test_tool_declares_integration(
    tool: type[llm.Tool],
    expected_name: str,
) -> None:
    """Each LLM tool must declare the integration that provides it."""
    assert tool.name == expected_name
    assert tool.integration == DOMAIN


def test_all_exported_tools_are_tagged() -> None:
    """Sanity check that the exported tool set is complete and tagged."""
    tools: list[type[llm.Tool]] = [SearchMovie, SearchTvShow, RequestMovie, RequestTvShow]
    for tool in tools:
        assert isinstance(tool, type)
        assert issubclass(tool, llm.Tool)
        assert tool.integration is not None
