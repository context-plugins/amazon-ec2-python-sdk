from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.volume_type import VolumeTypeOrStr


class EbsBlockDeviceResponse(SdkBaseModel):
    encrypted: Optional[bool] = Field(default=UNSET, alias="Encrypted")
    """Indicates whether the volume is encrypted."""

    delete_on_termination: Optional[bool] = Field(default=UNSET, alias="DeleteOnTermination")
    """Indicates whether the volume is deleted on instance termination."""

    iops: Optional[int] = Field(default=UNSET, alias="Iops")
    """The number of I/O operations per second (IOPS). For gp3, io1, and io2 volumes, this represents the number of IOPS
    that are provisioned for the volume. For gp2 volumes, this represents the baseline performance of the volume and the
    rate at which the volume accumulates I/O credits for bursting."""

    throughput: Optional[int] = Field(default=UNSET, alias="Throughput")
    """The throughput that the volume supports, in MiB/s."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """Identifier (key ID, key alias, key ARN, or alias ARN) of the customer managed KMS key to use for EBS
    encryption."""

    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The ID of the snapshot."""

    volume_size: Optional[int] = Field(default=UNSET, alias="VolumeSize")
    """The size of the volume, in GiBs."""

    volume_type: Optional[VolumeTypeOrStr] = Field(default=UNSET, alias="VolumeType")
    """The volume type. For more information, see Amazon EBS volume types in the Amazon EBS User Guide."""


class EbsBlockDeviceResponseDict(TypedDict):
    encrypted: NotRequired[bool]
    delete_on_termination: NotRequired[bool]
    iops: NotRequired[int]
    throughput: NotRequired[int]
    kms_key_id: NotRequired[str]
    snapshot_id: NotRequired[str]
    volume_size: NotRequired[int]
    volume_type: NotRequired[VolumeTypeOrStr]
