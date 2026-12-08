from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteSnapshotRequest(SdkBaseModel):
    action: Literal["DeleteSnapshot"] = Field(default="DeleteSnapshot", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    snapshot_id: str = Field(alias="SnapshotId")
    """The ID of the EBS snapshot."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteSnapshotRequestDict(TypedDict):
    action: Literal["DeleteSnapshot"]
    version: Literal["2016-11-15"]
    snapshot_id: str
    dry_run: NotRequired[bool]
