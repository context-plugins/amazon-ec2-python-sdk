from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RuleOption(SdkBaseModel):
    keyword: Optional[str] = Field(default=UNSET, alias="Keyword")
    """The Suricata keyword."""

    settings: Optional[list[str]] = Field(default=UNSET, alias="Settings")
    """The settings for the keyword."""


class RuleOptionDict(TypedDict):
    keyword: NotRequired[str]
    settings: NotRequired[list[str]]
