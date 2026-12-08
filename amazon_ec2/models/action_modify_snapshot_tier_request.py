from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.storage_tier_without_standard import StorageTierWithoutStandardOrStr


class ActionModifySnapshotTierRequest(SdkBaseModel):
    action: Literal["ModifySnapshotTier"] = Field(default="ModifySnapshotTier", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    snapshot_id: str = Field(alias="SnapshotId")
    """The ID of the snapshot."""

    storage_tier: Optional[StorageTierWithoutStandardOrStr] = Field(default=UNSET, alias="StorageTier")
    """The name of the storage tier. You must specify archive."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionModifySnapshotTierRequestDict(TypedDict):
    action: Literal["ModifySnapshotTier"]
    version: Literal["2016-11-15"]
    snapshot_id: str
    storage_tier: NotRequired[StorageTierWithoutStandardOrStr]
    dry_run: NotRequired[bool]
