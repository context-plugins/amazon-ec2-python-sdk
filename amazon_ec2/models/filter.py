from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Filter(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the filter. Filter names are case-sensitive."""

    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """The filter values. Filter values are case-sensitive. If you specify multiple values for a filter, the values are
    joined with an OR, and the request returns all results that match any of the specified values."""


class FilterDict(TypedDict):
    name: NotRequired[str]
    values: NotRequired[list[str]]
