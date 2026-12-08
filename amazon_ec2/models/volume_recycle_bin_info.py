from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_volume_recycle_bin_info import StateVolumeRecycleBinInfoOrStr
from .enums.volume_type_variant_ayetfp import VolumeTypeVariantAyetfpOrStr
from .operator_response import OperatorResponse, OperatorResponseDict


class VolumeRecycleBinInfo(SdkBaseModel):
    volume_id: Optional[str] = Field(default=UNSET, alias="VolumeId")
    """The ID of the volume."""

    volume_type: Optional[VolumeTypeVariantAyetfpOrStr] = Field(default=UNSET, alias="VolumeType")
    """The volume type."""

    state: Optional[StateVolumeRecycleBinInfoOrStr] = Field(default=UNSET, alias="State")
    """The state of the volume."""

    size: Optional[int] = Field(default=UNSET, alias="Size")
    """The size of the volume, in GiB."""

    iops: Optional[int] = Field(default=UNSET, alias="Iops")
    """The number of I/O operations per second (IOPS) for the volume."""

    throughput: Optional[int] = Field(default=UNSET, alias="Throughput")
    """The throughput that the volume supports, in MiB/s."""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """The ARN of the Outpost on which the volume is stored. For more information, see Amazon EBS volumes on Outposts in
    the Amazon EBS User Guide."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone for the volume."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone for the volume."""

    source_volume_id: Optional[str] = Field(default=UNSET, alias="SourceVolumeId")
    """The ID of the source volume."""

    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The snapshot from which the volume was created, if applicable."""

    operator: Optional[OperatorResponse] = Field(default=UNSET, alias="Operator")
    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTime")
    """The time stamp when volume creation was initiated."""

    recycle_bin_enter_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="RecycleBinEnterTime")
    """The date and time when the volume entered the Recycle Bin."""

    recycle_bin_exit_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="RecycleBinExitTime")
    """The date and time when the volume is to be permanently deleted from the Recycle Bin."""


class VolumeRecycleBinInfoDict(TypedDict):
    volume_id: NotRequired[str]
    volume_type: NotRequired[VolumeTypeVariantAyetfpOrStr]
    state: NotRequired[StateVolumeRecycleBinInfoOrStr]
    size: NotRequired[int]
    iops: NotRequired[int]
    throughput: NotRequired[int]
    outpost_arn: NotRequired[str]
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    source_volume_id: NotRequired[str]
    snapshot_id: NotRequired[str]
    operator: NotRequired[OperatorResponseDict]
    create_time: NotRequired[RFC3339DateTime]
    recycle_bin_enter_time: NotRequired[RFC3339DateTime]
    recycle_bin_exit_time: NotRequired[RFC3339DateTime]
