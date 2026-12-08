from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_blockallsharing import StateBlockallsharingOrStr


class ActionEnableSnapshotBlockPublicAccessRequest(SdkBaseModel):
    action: Literal["EnableSnapshotBlockPublicAccess"] = Field(
        default="EnableSnapshotBlockPublicAccess", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    state: StateBlockallsharingOrStr = Field(alias="State")
    """The mode in which to enable block public access for snapshots for the Region. Specify one of the following
    values: block-all-sharing - Prevents all public sharing of snapshots in the Region. Users in the account will no
    longer be able to request new public sharing. Additionally, snapshots that are already publicly shared are treated
    as private and they are no longer publicly available. block-new-sharing - Prevents only new public sharing of
    snapshots in the Region. Users in the account will no longer be able to request new public sharing. However,
    snapshots that are already publicly shared, re"""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionEnableSnapshotBlockPublicAccessRequestDict(TypedDict):
    action: Literal["EnableSnapshotBlockPublicAccess"]
    version: Literal["2016-11-15"]
    state: StateBlockallsharingOrStr
    dry_run: NotRequired[bool]
