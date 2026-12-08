from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .prefix_list_entry import PrefixListEntry, PrefixListEntryDict


class GetManagedPrefixListEntriesResult(SdkBaseModel):
    entries: Optional[list[PrefixListEntry]] = Field(default=UNSET, alias="Entries")
    """Information about the prefix list entries."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetManagedPrefixListEntriesResultDict(TypedDict):
    entries: NotRequired[list[PrefixListEntryDict]]
    next_token: NotRequired[str]
