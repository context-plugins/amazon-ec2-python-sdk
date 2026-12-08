from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.volume_type import VolumeTypeOrStr


class EbsBlockDevice(SdkBaseModel):
    delete_on_termination: Optional[bool] = Field(default=UNSET, alias="DeleteOnTermination")
    """Indicates whether the EBS volume is deleted on instance termination. For more information, see Preserving Amazon
    EBS volumes on instance termination in the Amazon EC2 User Guide."""

    iops: Optional[int] = Field(default=UNSET, alias="Iops")
    """The number of I/O operations per second (IOPS). For gp3, io1, and io2 volumes, this represents the number of IOPS
    that are provisioned for the volume. For gp2 volumes, this represents the baseline performance of the volume and the
    rate at which the volume accumulates I/O credits for bursting. The following are the supported values for each
    volume type: gp3: 3,000 - 80,000 IOPS io1: 100 - 64,000 IOPS io2: 100 - 256,000 IOPS For io2 volumes, you can
    achieve up to 256,000 IOPS on instances built on the Nitro System. On other instances, you can achieve performance
    up to 32,000 IOPS. This parameter"""

    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The ID of the snapshot."""

    volume_size: Optional[int] = Field(default=UNSET, alias="VolumeSize")
    """The size of the volume, in GiBs. You must specify either a snapshot ID or a volume size. If you specify a
    snapshot, the default is the snapshot size. You can specify a volume size that is equal to or larger than the
    snapshot size. The following are the supported sizes for each volume type: gp2: 1 - 16,384 GiB gp3: 1 - 65,536 GiB
    io1: 4 - 16,384 GiB io2: 4 - 65,536 GiB st1 and sc1: 125 - 16,384 GiB standard: 1 - 1024 GiB"""

    volume_type: Optional[VolumeTypeOrStr] = Field(default=UNSET, alias="VolumeType")
    """The volume type. For more information, see Amazon EBS volume types in the Amazon EBS User Guide."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """Identifier (key ID, key alias, key ARN, or alias ARN) of the customer managed KMS key to use for EBS encryption.
    This parameter is only supported on BlockDeviceMapping objects called by RunInstances, RequestSpotFleet, and
    RequestSpotInstances."""

    throughput: Optional[int] = Field(default=UNSET, alias="Throughput")
    """The throughput that the volume supports, in MiB/s. This parameter is valid only for gp3 volumes. Valid Range:
    Minimum value of 125. Maximum value of 2,000."""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """The ARN of the Outpost on which the snapshot is stored. This parameter is not supported when using
    CreateImage."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone where the EBS volume will be created (for example, us-east-1a). Either AvailabilityZone or
    AvailabilityZoneId can be specified, but not both. If neither is specified, Amazon EC2 automatically selects an
    Availability Zone within the Region. This parameter is not supported when using CreateFleet, CreateImage,
    DescribeImages, RequestSpotFleet, RequestSpotInstances, and RunInstances."""

    encrypted: Optional[bool] = Field(default=UNSET, alias="Encrypted")
    """Indicates whether the encryption state of an EBS volume is changed while being restored from a backing snapshot.
    The effect of setting the encryption state to true depends on the volume origin (new or from a snapshot), starting
    encryption state, ownership, and whether encryption by default is enabled. For more information, see Amazon EBS
    encryption in the Amazon EBS User Guide. In no case can you remove encryption from an encrypted volume. Encrypted
    volumes can only be attached to instances that support Amazon EBS encryption. For more information, see Supported
    instance types. This parameter i"""

    volume_initialization_rate: Optional[int] = Field(default=UNSET, alias="VolumeInitializationRate")
    """Specifies the Amazon EBS Provisioned Rate for Volume Initialization (volume initialization rate), in MiB/s, at
    which to download the snapshot blocks from Amazon S3 to the volume. This is also known as volume initialization.
    Specifying a volume initialization rate ensures that the volume is initialized at a predictable and consistent rate
    after creation. For more information, see Initialize Amazon EBS volumes in the Amazon EC2 User Guide. This parameter
    is supported only for volumes created from snapshots. Omit this parameter if: You want to create the volume using
    fast snapshot restore. You mu"""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone where the EBS volume will be created (for example, use1-az1). Either
    AvailabilityZone or AvailabilityZoneId can be specified, but not both. If neither is specified, Amazon EC2
    automatically selects an Availability Zone within the Region. This parameter is not supported when using
    CreateFleet, CreateImage, DescribeImages, RequestSpotFleet, RequestSpotInstances, and RunInstances."""

    ebs_card_index: Optional[int] = Field(default=UNSET, alias="EbsCardIndex")
    """The index of the EBS card. Some instance types support multiple EBS cards. The default EBS card index is 0."""


class EbsBlockDeviceDict(TypedDict):
    delete_on_termination: NotRequired[bool]
    iops: NotRequired[int]
    snapshot_id: NotRequired[str]
    volume_size: NotRequired[int]
    volume_type: NotRequired[VolumeTypeOrStr]
    kms_key_id: NotRequired[str]
    throughput: NotRequired[int]
    outpost_arn: NotRequired[str]
    availability_zone: NotRequired[str]
    encrypted: NotRequired[bool]
    volume_initialization_rate: NotRequired[int]
    availability_zone_id: NotRequired[str]
    ebs_card_index: NotRequired[int]
