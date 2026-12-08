from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.volume_type_variant_ayetfp import VolumeTypeVariantAyetfpOrStr


class LaunchTemplateEbsBlockDeviceAmazonElasticComputeCloudOperationsApi(SdkBaseModel):
    encrypted: Optional[bool] = Field(default=UNSET, alias="Encrypted")
    """Indicates whether the EBS volume is encrypted."""

    delete_on_termination: Optional[bool] = Field(default=UNSET, alias="DeleteOnTermination")
    """Indicates whether the EBS volume is deleted on instance termination."""

    iops: Optional[int] = Field(default=UNSET, alias="Iops")
    """The number of I/O operations per second (IOPS) that the volume supports."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """Identifier (key ID, key alias, key ARN, or alias ARN) of the customer managed KMS key to use for EBS
    encryption."""

    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The ID of the snapshot."""

    volume_size: Optional[int] = Field(default=UNSET, alias="VolumeSize")
    """The size of the volume, in GiB."""

    volume_type: Optional[VolumeTypeVariantAyetfpOrStr] = Field(default=UNSET, alias="VolumeType")
    """The volume type."""

    throughput: Optional[int] = Field(default=UNSET, alias="Throughput")
    """The throughput that the volume supports, in MiB/s."""

    volume_initialization_rate: Optional[int] = Field(default=UNSET, alias="VolumeInitializationRate")
    """The Amazon EBS Provisioned Rate for Volume Initialization (volume initialization rate) specified for the volume,
    in MiB/s. If no volume initialization rate was specified, the value is null."""

    ebs_card_index: Optional[int] = Field(default=UNSET, alias="EbsCardIndex")
    """The index of the EBS card. Some instance types support multiple EBS cards. The default EBS card index is 0."""


class LaunchTemplateEbsBlockDeviceAmazonElasticComputeCloudOperationsApiDict(TypedDict):
    encrypted: NotRequired[bool]
    delete_on_termination: NotRequired[bool]
    iops: NotRequired[int]
    kms_key_id: NotRequired[str]
    snapshot_id: NotRequired[str]
    volume_size: NotRequired[int]
    volume_type: NotRequired[VolumeTypeVariantAyetfpOrStr]
    throughput: NotRequired[int]
    volume_initialization_rate: NotRequired[int]
    ebs_card_index: NotRequired[int]
