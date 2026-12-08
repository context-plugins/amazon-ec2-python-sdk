from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionGetManagedPrefixListEntriesRequest(SdkBaseModel):
    action: Literal["GetManagedPrefixListEntries"] = Field(default="GetManagedPrefixListEntries", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    prefix_list_id: str = Field(alias="PrefixListId")
    """The ID of the prefix list."""

    target_version: Optional[int] = Field(default=UNSET, alias="TargetVersion")
    """The version of the prefix list for which to return the entries. The default is the current version."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ActionGetManagedPrefixListEntriesRequestDict(TypedDict):
    action: Literal["GetManagedPrefixListEntries"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    prefix_list_id: str
    target_version: NotRequired[int]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
