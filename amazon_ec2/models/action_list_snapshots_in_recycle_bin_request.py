from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionListSnapshotsInRecycleBinRequest(SdkBaseModel):
    action: Literal["ListSnapshotsInRecycleBin"] = Field(default="ListSnapshotsInRecycleBin", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    snapshot_ids: Optional[list[str]] = Field(default=UNSET, alias="SnapshotIds")
    """The IDs of the snapshots to list. Omit this parameter to list all of the snapshots that are in the Recycle
    Bin."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionListSnapshotsInRecycleBinRequestDict(TypedDict):
    action: Literal["ListSnapshotsInRecycleBin"]
    version: Literal["2016-11-15"]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    snapshot_ids: NotRequired[list[str]]
    dry_run: NotRequired[bool]
