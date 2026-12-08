from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionRestoreManagedPrefixListVersionRequest(SdkBaseModel):
    action: Literal["RestoreManagedPrefixListVersion"] = Field(
        default="RestoreManagedPrefixListVersion", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    prefix_list_id: str = Field(alias="PrefixListId")
    """The ID of the prefix list."""

    previous_version: int = Field(alias="PreviousVersion")
    """The version to restore."""

    current_version: int = Field(alias="CurrentVersion")
    """The current version number for the prefix list."""


class ActionRestoreManagedPrefixListVersionRequestDict(TypedDict):
    action: Literal["RestoreManagedPrefixListVersion"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    prefix_list_id: str
    previous_version: int
    current_version: int
