from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .managed_prefix_list import ManagedPrefixList, ManagedPrefixListDict


class DescribeManagedPrefixListsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""

    prefix_lists: Optional[list[ManagedPrefixList]] = Field(default=UNSET, alias="PrefixLists")
    """Information about the prefix lists."""


class DescribeManagedPrefixListsResultDict(TypedDict):
    next_token: NotRequired[str]
    prefix_lists: NotRequired[list[ManagedPrefixListDict]]
