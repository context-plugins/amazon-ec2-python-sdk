from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.volume_type_amazon_elastic_compute_cloud_volume_api import VolumeTypeAmazonElasticComputeCloudVolumeApiOrStr
from .operator_request import OperatorRequest, OperatorRequestDict
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateVolumeRequest(SdkBaseModel):
    action: Literal["CreateVolume"] = Field(default="CreateVolume", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The ID of the Availability Zone in which to create the volume. For example, us-east-1a. Either AvailabilityZone
    or AvailabilityZoneId must be specified, but not both."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone in which to create the volume. For example, use1-az1. Either AvailabilityZone or
    AvailabilityZoneId must be specified, but not both."""

    encrypted: Optional[bool] = Field(default=UNSET, alias="Encrypted")
    """Indicates whether the volume should be encrypted. The effect of setting the encryption state to true depends on
    the volume origin (new or from a snapshot), starting encryption state, ownership, and whether encryption by default
    is enabled. For more information, see Encryption by default in the Amazon EBS User Guide. Encrypted Amazon EBS
    volumes must be attached to instances that support Amazon EBS encryption. For more information, see Supported
    instance types."""

    iops: Optional[int] = Field(default=UNSET, alias="Iops")
    """The number of I/O operations per second (IOPS) to provision for the volume. Required for io1 and io2 volumes.
    Optional for gp3 volumes. Omit for all other volume types. Valid ranges: gp3: 3,000 (default) - 80,000 IOPS io1: 100
    - 64,000 IOPS io2: 100 - 256,000 IOPS Instances built on the Nitro System can support up to 256,000 IOPS. Other
    instances can support up to 32,000 IOPS."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The identifier of the KMS key to use for Amazon EBS encryption. If this parameter is not specified, your KMS key
    for Amazon EBS is used. If KmsKeyId is specified, the encrypted state must be true. You can specify the KMS key
    using any of the following: Key ID. For example, 1234abcd-12ab-34cd-56ef-1234567890ab. Key alias. For example,
    alias/ExampleAlias. Key ARN. For example,
    arn:aws:kms:us-east-1:012345678910:key/1234abcd-12ab-34cd-56ef-1234567890ab. Alias ARN. For example,
    arn:aws:kms:us-east-1:012345678910:alias/ExampleAlias. Amazon Web Services authenticates the KMS key asynchronously.
    Ther"""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """The Amazon Resource Name (ARN) of the Outpost on which to create the volume. If you intend to use a volume with
    an instance running on an outpost, then you must create the volume on the same outpost as the instance. You can't
    use a volume created in an Amazon Web Services Region with an instance on an Amazon Web Services outpost, or the
    other way around."""

    size: Optional[int] = Field(default=UNSET, alias="Size")
    """The size of the volume, in GiBs. You must specify either a snapshot ID or a volume size. If you specify a
    snapshot, the default is the snapshot size, and you can specify a volume size that is equal to or larger than the
    snapshot size. Valid sizes: gp2: 1 - 16,384 GiB gp3: 1 - 65,536 GiB io1: 4 - 16,384 GiB io2: 4 - 65,536 GiB st1 and
    sc1: 125 - 16,384 GiB standard: 1 - 1024 GiB"""

    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The snapshot from which to create the volume. You must specify either a snapshot ID or a volume size."""

    volume_type: Optional[VolumeTypeAmazonElasticComputeCloudVolumeApiOrStr] = Field(default=UNSET, alias="VolumeType")
    """The volume type. This parameter can be one of the following values: General Purpose SSD: gp2 | gp3 Provisioned
    IOPS SSD: io1 | io2 Throughput Optimized HDD: st1 Cold HDD: sc1 Magnetic: standard Throughput Optimized HDD (st1)
    and Cold HDD (sc1) volumes can't be used as boot volumes. For more information, see Amazon EBS volume types in the
    Amazon EBS User Guide. Default: gp2"""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the volume during creation."""

    multi_attach_enabled: Optional[bool] = Field(default=UNSET, alias="MultiAttachEnabled")
    """Indicates whether to enable Amazon EBS Multi-Attach. If you enable Multi-Attach, you can attach the volume to up
    to 16 Instances built on the Nitro System in the same Availability Zone. This parameter is supported with io1 and
    io2 volumes only. For more information, see Amazon EBS Multi-Attach in the Amazon EBS User Guide."""

    throughput: Optional[int] = Field(default=UNSET, alias="Throughput")
    """The throughput to provision for the volume, in MiB/s. Supported for gp3 volumes only. Omit for all other volume
    types. Valid Range: 125 - 2000 MiB/s"""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensure Idempotency."""

    volume_initialization_rate: Optional[int] = Field(default=UNSET, alias="VolumeInitializationRate")
    """Specifies the Amazon EBS Provisioned Rate for Volume Initialization (volume initialization rate), in MiB/s, at
    which to download the snapshot blocks from Amazon S3 to the volume. This is also known as volume initialization.
    Specifying a volume initialization rate ensures that the volume is initialized at a predictable and consistent rate
    after creation. This parameter is supported only for volumes created from snapshots. Omit this parameter if: You
    want to create the volume using fast snapshot restore. You must specify a snapshot that is enabled for fast snapshot
    restore. In this case, the vol"""

    operator: Optional[OperatorRequest] = Field(default=UNSET, alias="Operator")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateVolumeRequestDict(TypedDict):
    action: Literal["CreateVolume"]
    version: Literal["2016-11-15"]
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    encrypted: NotRequired[bool]
    iops: NotRequired[int]
    kms_key_id: NotRequired[str]
    outpost_arn: NotRequired[str]
    size: NotRequired[int]
    snapshot_id: NotRequired[str]
    volume_type: NotRequired[VolumeTypeAmazonElasticComputeCloudVolumeApiOrStr]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    multi_attach_enabled: NotRequired[bool]
    throughput: NotRequired[int]
    client_token: NotRequired[str]
    volume_initialization_rate: NotRequired[int]
    operator: NotRequired[OperatorRequestDict]
    dry_run: NotRequired[bool]
