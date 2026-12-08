from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.lock_state import LockStateOrStr


class LockedSnapshotsInfo(SdkBaseModel):
    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The account ID of the Amazon Web Services account that owns the snapshot."""

    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The ID of the snapshot."""

    lock_state: Optional[LockStateOrStr] = Field(default=UNSET, alias="LockState")
    """The state of the snapshot lock. Valid states include: compliance-cooloff - The snapshot has been locked in
    compliance mode but it is still within the cooling-off period. The snapshot can't be deleted, but it can be unlocked
    and the lock settings can be modified by users with appropriate permissions. governance - The snapshot is locked in
    governance mode. The snapshot can't be deleted, but it can be unlocked and the lock settings can be modified by
    users with appropriate permissions. compliance - The snapshot is locked in compliance mode and the cooling-off
    period has expired. The snapshot can'"""

    lock_duration: Optional[int] = Field(default=UNSET, alias="LockDuration")
    """The period of time for which the snapshot is locked, in days."""

    cool_off_period: Optional[int] = Field(default=UNSET, alias="CoolOffPeriod")
    """The compliance mode cooling-off period, in hours."""

    cool_off_period_expires_on: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CoolOffPeriodExpiresOn")
    """The date and time at which the compliance mode cooling-off period expires, in the UTC time zone
    (YYYY-MM-DDThh:mm:ss.sssZ)."""

    lock_created_on: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LockCreatedOn")
    """The date and time at which the snapshot was locked, in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ)."""

    lock_duration_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LockDurationStartTime")
    """The date and time at which the lock duration started, in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ). If you
    lock a snapshot that is in the pending state, the lock duration starts only once the snapshot enters the completed
    state."""

    lock_expires_on: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LockExpiresOn")
    """The date and time at which the lock will expire, in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ)."""


class LockedSnapshotsInfoDict(TypedDict):
    owner_id: NotRequired[str]
    snapshot_id: NotRequired[str]
    lock_state: NotRequired[LockStateOrStr]
    lock_duration: NotRequired[int]
    cool_off_period: NotRequired[int]
    cool_off_period_expires_on: NotRequired[RFC3339DateTime]
    lock_created_on: NotRequired[RFC3339DateTime]
    lock_duration_start_time: NotRequired[RFC3339DateTime]
    lock_expires_on: NotRequired[RFC3339DateTime]
