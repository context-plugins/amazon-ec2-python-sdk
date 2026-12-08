from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_fast_snapshot_restore_api import (
    StateAmazonElasticComputeCloudFastSnapshotRestoreApiOrStr,
)


class DescribeFastSnapshotRestoreSuccessItem(SdkBaseModel):
    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The ID of the snapshot."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone."""

    state: Optional[StateAmazonElasticComputeCloudFastSnapshotRestoreApiOrStr] = Field(default=UNSET, alias="State")
    """The state of fast snapshot restores."""

    state_transition_reason: Optional[str] = Field(default=UNSET, alias="StateTransitionReason")
    """The reason for the state transition. The possible values are as follows: Client.UserInitiated - The state
    successfully transitioned to enabling or disabling. Client.UserInitiated - Lifecycle state transition - The state
    successfully transitioned to optimizing, enabled, or disabled."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that enabled fast snapshot restores on the snapshot."""

    owner_alias: Optional[str] = Field(default=UNSET, alias="OwnerAlias")
    """The Amazon Web Services owner alias that enabled fast snapshot restores on the snapshot. This is intended for
    future use."""

    enabling_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EnablingTime")
    """The time at which fast snapshot restores entered the enabling state."""

    optimizing_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="OptimizingTime")
    """The time at which fast snapshot restores entered the optimizing state."""

    enabled_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EnabledTime")
    """The time at which fast snapshot restores entered the enabled state."""

    disabling_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DisablingTime")
    """The time at which fast snapshot restores entered the disabling state."""

    disabled_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DisabledTime")
    """The time at which fast snapshot restores entered the disabled state."""


class DescribeFastSnapshotRestoreSuccessItemDict(TypedDict):
    snapshot_id: NotRequired[str]
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudFastSnapshotRestoreApiOrStr]
    state_transition_reason: NotRequired[str]
    owner_id: NotRequired[str]
    owner_alias: NotRequired[str]
    enabling_time: NotRequired[RFC3339DateTime]
    optimizing_time: NotRequired[RFC3339DateTime]
    enabled_time: NotRequired[RFC3339DateTime]
    disabling_time: NotRequired[RFC3339DateTime]
    disabled_time: NotRequired[RFC3339DateTime]
