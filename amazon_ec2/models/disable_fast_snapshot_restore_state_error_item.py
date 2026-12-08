from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .disable_fast_snapshot_restore_state_error import (
    DisableFastSnapshotRestoreStateError,
    DisableFastSnapshotRestoreStateErrorDict,
)


class DisableFastSnapshotRestoreStateErrorItem(SdkBaseModel):
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone."""

    error: Optional[DisableFastSnapshotRestoreStateError] = Field(default=UNSET, alias="Error")


class DisableFastSnapshotRestoreStateErrorItemDict(TypedDict):
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    error: NotRequired[DisableFastSnapshotRestoreStateErrorDict]
