from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .prefix_list import PrefixList, PrefixListDict


class DescribePrefixListsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""

    prefix_lists: Optional[list[PrefixList]] = Field(default=UNSET, alias="PrefixLists")
    """All available prefix lists."""


class DescribePrefixListsResultDict(TypedDict):
    next_token: NotRequired[str]
    prefix_lists: NotRequired[list[PrefixListDict]]
