from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.sse_type import SseTypeOrStr
from .enums.state_amazon_elastic_compute_cloud_snapshot_api import StateAmazonElasticComputeCloudSnapshotApiOrStr
from .tag_model import TagModel, TagModelDict


class SnapshotInfo(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Description specified by the CreateSnapshotRequest that has been applied to all snapshots."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Tags associated with this snapshot."""

    encrypted: Optional[bool] = Field(default=UNSET, alias="Encrypted")
    """Indicates whether the snapshot is encrypted."""

    volume_id: Optional[str] = Field(default=UNSET, alias="VolumeId")
    """Source volume from which this snapshot was created."""

    state: Optional[StateAmazonElasticComputeCloudSnapshotApiOrStr] = Field(default=UNSET, alias="State")
    """Current state of the snapshot."""

    volume_size: Optional[int] = Field(default=UNSET, alias="VolumeSize")
    """Size of the volume from which this snapshot was created."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """Time this snapshot was started. This is the same for all snapshots initiated by the same request."""

    progress: Optional[str] = Field(default=UNSET, alias="Progress")
    """Progress this snapshot has made towards completing."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """Account id used when creating this snapshot."""

    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """Snapshot id that can be used to describe this snapshot."""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """The ARN of the Outpost on which the snapshot is stored. For more information, see Amazon EBS local snapshots on
    Outposts in the Amazon EBS User Guide."""

    sse_type: Optional[SseTypeOrStr] = Field(default=UNSET, alias="SseType")
    """Reserved for future use."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone or Local Zone of the snapshots. For example, us-west-1a (Availability Zone) or
    us-west-2-lax-1a (Local Zone)."""


class SnapshotInfoDict(TypedDict):
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    encrypted: NotRequired[bool]
    volume_id: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudSnapshotApiOrStr]
    volume_size: NotRequired[int]
    start_time: NotRequired[RFC3339DateTime]
    progress: NotRequired[str]
    owner_id: NotRequired[str]
    snapshot_id: NotRequired[str]
    outpost_arn: NotRequired[str]
    sse_type: NotRequired[SseTypeOrStr]
    availability_zone: NotRequired[str]
