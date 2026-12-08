from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionEnableFastSnapshotRestoresRequest(SdkBaseModel):
    action: Literal["EnableFastSnapshotRestores"] = Field(default="EnableFastSnapshotRestores", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """One or more Availability Zones. For example, us-east-2a. Either AvailabilityZone or AvailabilityZoneId must be
    specified in the request, but not both."""

    availability_zone_ids: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZoneIds")
    """One or more Availability Zone IDs. For example, use2-az1. Either AvailabilityZone or AvailabilityZoneId must be
    specified in the request, but not both."""

    source_snapshot_ids: list[str] = Field(alias="SourceSnapshotIds")
    """The IDs of one or more snapshots. For example, snap-1234567890abcdef0. You can specify a snapshot that was shared
    with you from another Amazon Web Services account."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionEnableFastSnapshotRestoresRequestDict(TypedDict):
    action: Literal["EnableFastSnapshotRestores"]
    version: Literal["2016-11-15"]
    availability_zones: NotRequired[list[str]]
    availability_zone_ids: NotRequired[list[str]]
    source_snapshot_ids: list[str]
    dry_run: NotRequired[bool]
