from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.sse_type_amazon_elastic_compute_cloud_operations_api import (
    SseTypeAmazonElasticComputeCloudOperationsApiOrStr,
)
from .enums.state_volume import StateVolumeOrStr
from .enums.volume_type_variant_ayetfp import VolumeTypeVariantAyetfpOrStr
from .operator_response import OperatorResponse, OperatorResponseDict
from .tag_model import TagModel, TagModelDict
from .volume_attachment import VolumeAttachment, VolumeAttachmentDict


class Volume(SdkBaseModel):
    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone for the volume."""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """The Amazon Resource Name (ARN) of the Outpost."""

    source_volume_id: Optional[str] = Field(default=UNSET, alias="SourceVolumeId")
    """The ID of the source volume from which the volume copy was created. Only for volume copies."""

    iops: Optional[int] = Field(default=UNSET, alias="Iops")
    """The number of I/O operations per second (IOPS). For gp3, io1, and io2 volumes, this represents the number of IOPS
    that are provisioned for the volume. For gp2 volumes, this represents the baseline performance of the volume and the
    rate at which the volume accumulates I/O credits for bursting."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the volume."""

    volume_type: Optional[VolumeTypeVariantAyetfpOrStr] = Field(default=UNSET, alias="VolumeType")
    """The volume type."""

    fast_restored: Optional[bool] = Field(default=UNSET, alias="FastRestored")
    """This parameter is not returned by CreateVolume. Indicates whether the volume was created using fast snapshot
    restore."""

    multi_attach_enabled: Optional[bool] = Field(default=UNSET, alias="MultiAttachEnabled")
    """Indicates whether Amazon EBS Multi-Attach is enabled."""

    throughput: Optional[int] = Field(default=UNSET, alias="Throughput")
    """The throughput that the volume supports, in MiB/s."""

    sse_type: Optional[SseTypeAmazonElasticComputeCloudOperationsApiOrStr] = Field(default=UNSET, alias="SseType")
    """This parameter is not returned by CreateVolume. Reserved for future use."""

    operator: Optional[OperatorResponse] = Field(default=UNSET, alias="Operator")
    volume_initialization_rate: Optional[int] = Field(default=UNSET, alias="VolumeInitializationRate")
    """The Amazon EBS Provisioned Rate for Volume Initialization (volume initialization rate) specified for the volume
    during creation, in MiB/s. If no volume initialization rate was specified, the value is null."""

    volume_arn: Optional[str] = Field(default=UNSET, alias="VolumeArn")
    """The Amazon Resource Name (ARN) of the volume."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the volume."""

    volume_id: Optional[str] = Field(default=UNSET, alias="VolumeId")
    """The ID of the volume."""

    size: Optional[int] = Field(default=UNSET, alias="Size")
    """The size of the volume, in GiBs."""

    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The snapshot from which the volume was created, if applicable."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone for the volume."""

    state: Optional[StateVolumeOrStr] = Field(default=UNSET, alias="State")
    """The volume state."""

    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTime")
    """The time stamp when volume creation was initiated."""

    attachments: Optional[list[VolumeAttachment]] = Field(default=UNSET, alias="Attachments")
    """This parameter is not returned by CreateVolume. Information about the volume attachments."""

    encrypted: Optional[bool] = Field(default=UNSET, alias="Encrypted")
    """Indicates whether the volume is encrypted."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The Amazon Resource Name (ARN) of the KMS key that was used to protect the volume encryption key for the
    volume."""


class VolumeDict(TypedDict):
    availability_zone_id: NotRequired[str]
    outpost_arn: NotRequired[str]
    source_volume_id: NotRequired[str]
    iops: NotRequired[int]
    tags: NotRequired[list[TagModelDict]]
    volume_type: NotRequired[VolumeTypeVariantAyetfpOrStr]
    fast_restored: NotRequired[bool]
    multi_attach_enabled: NotRequired[bool]
    throughput: NotRequired[int]
    sse_type: NotRequired[SseTypeAmazonElasticComputeCloudOperationsApiOrStr]
    operator: NotRequired[OperatorResponseDict]
    volume_initialization_rate: NotRequired[int]
    volume_arn: NotRequired[str]
    owner_id: NotRequired[str]
    volume_id: NotRequired[str]
    size: NotRequired[int]
    snapshot_id: NotRequired[str]
    availability_zone: NotRequired[str]
    state: NotRequired[StateVolumeOrStr]
    create_time: NotRequired[RFC3339DateTime]
    attachments: NotRequired[list[VolumeAttachmentDict]]
    encrypted: NotRequired[bool]
    kms_key_id: NotRequired[str]
