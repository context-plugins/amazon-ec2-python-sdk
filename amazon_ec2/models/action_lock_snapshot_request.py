from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.lock_mode import LockModeOrStr


class ActionLockSnapshotRequest(SdkBaseModel):
    action: Literal["LockSnapshot"] = Field(default="LockSnapshot", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    snapshot_id: str = Field(alias="SnapshotId")
    """The ID of the snapshot to lock."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    lock_mode: LockModeOrStr = Field(alias="LockMode")
    """The mode in which to lock the snapshot. Specify one of the following: governance - Locks the snapshot in
    governance mode. Snapshots locked in governance mode can't be deleted until one of the following conditions are met:
    The lock duration expires. The snapshot is unlocked by a user with the appropriate permissions. Users with the
    appropriate IAM permissions can unlock the snapshot, increase or decrease the lock duration, and change the lock
    mode to compliance at any time. If you lock a snapshot in governance mode, omit CoolOffPeriod. compliance - Locks
    the snapshot in compliance mode. Snapsho"""

    cool_off_period: Optional[int] = Field(default=UNSET, alias="CoolOffPeriod")
    """The cooling-off period during which you can unlock the snapshot or modify the lock settings after locking the
    snapshot in compliance mode, in hours. After the cooling-off period expires, you can't unlock or delete the
    snapshot, decrease the lock duration, or change the lock mode. You can increase the lock duration after the
    cooling-off period expires. The cooling-off period is optional when locking a snapshot in compliance mode. If you
    are locking the snapshot in governance mode, omit this parameter. To lock the snapshot in compliance mode
    immediately without a cooling-off period, omit this pa"""

    lock_duration: Optional[int] = Field(default=UNSET, alias="LockDuration")
    """The period of time for which to lock the snapshot, in days. The snapshot lock will automatically expire after
    this period lapses. You must specify either this parameter or ExpirationDate, but not both. Allowed values: Min: 1,
    max 36500"""

    expiration_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpirationDate")
    """The date and time at which the snapshot lock is to automatically expire, in the UTC time zone
    (YYYY-MM-DDThh:mm:ss.sssZ). You must specify either this parameter or LockDuration, but not both."""


class ActionLockSnapshotRequestDict(TypedDict):
    action: Literal["LockSnapshot"]
    version: Literal["2016-11-15"]
    snapshot_id: str
    dry_run: NotRequired[bool]
    lock_mode: LockModeOrStr
    cool_off_period: NotRequired[int]
    lock_duration: NotRequired[int]
    expiration_date: NotRequired[RFC3339DateTime]
