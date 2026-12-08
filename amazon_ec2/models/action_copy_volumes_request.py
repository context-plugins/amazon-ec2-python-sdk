from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.volume_type_variant_bunrtj import VolumeTypeVariantBunrtjOrStr
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCopyVolumesRequest(SdkBaseModel):
    action: Literal["CopyVolumes"] = Field(default="CopyVolumes", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    source_volume_id: str = Field(alias="SourceVolumeId")
    """The ID of the source EBS volume to copy."""

    iops: Optional[int] = Field(default=UNSET, alias="Iops")
    """The number of I/O operations per second (IOPS) to provision for the volume copy. Required for io1 and io2
    volumes. Optional for gp3 volumes. Omit for all other volume types. Full provisioned IOPS performance can be
    achieved only once the volume copy is fully initialized. Valid ranges: gp3: 3,000 (default) - 80,000 IOPS io1: 100 -
    64,000 IOPS io2: 100 - 256,000 IOPS Instances built on the Nitro System can support up to 256,000 IOPS. Other
    instances can support up to 32,000 IOPS."""

    size: Optional[int] = Field(default=UNSET, alias="Size")
    """The size of the volume copy, in GiBs. The size must be equal to or greater than the size of the source volume. If
    not specified, the size defaults to the size of the source volume. Maximum supported sizes: gp2: 16,384 GiB gp3:
    65,536 GiB io1: 16,384 GiB io2: 65,536 GiB st1 and sc1: 16,384 GiB standard: 1024 GiB"""

    volume_type: Optional[VolumeTypeVariantBunrtjOrStr] = Field(default=UNSET, alias="VolumeType")
    """The volume type for the volume copy. If not specified, the volume type defaults to gp2."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the volume copy during creation."""

    multi_attach_enabled: Optional[bool] = Field(default=UNSET, alias="MultiAttachEnabled")
    """Indicates whether to enable Amazon EBS Multi-Attach for the volume copy. If you enable Multi-Attach, you can
    attach the volume to up to 16 Nitro instances in the same Availability Zone simultaneously. Supported with io1 and
    io2 volumes only. For more information, see Amazon EBS Multi-Attach."""

    throughput: Optional[int] = Field(default=UNSET, alias="Throughput")
    """The throughput to provision for the volume copy, in MiB/s. Supported for gp3 volumes only. Omit for all other
    volume types. Full provisioned throughput performance can be achieved only once the volume copy is fully
    initialized. Valid Range: 125 - 2000 MiB/s"""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensure Idempotency."""

    encrypted: Optional[bool] = Field(default=UNSET, alias="Encrypted")
    """Indicates whether to encrypt the volume copy. If the source volume is encrypted, the service always encrypts the
    copy regardless of this value. Set to true to encrypt a copy of an unencrypted source volume during the copy
    operation. If you set Encrypted to true but do not specify KmsKeyId, the service uses the default KMS key for EBS
    encryption in your account."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The identifier of the KMS key to use for encryption of the volume copy. Specify a symmetric encryption KMS key.
    You can specify a KMS key using the key ID, key ARN, alias name, or alias ARN. If you set Encrypted to true but do
    not specify this parameter, the service uses the default KMS key for EBS encryption in your account. For
    cross-account volume copies, this must be a KMS key in the calling account."""


class ActionCopyVolumesRequestDict(TypedDict):
    action: Literal["CopyVolumes"]
    version: Literal["2016-11-15"]
    source_volume_id: str
    iops: NotRequired[int]
    size: NotRequired[int]
    volume_type: NotRequired[VolumeTypeVariantBunrtjOrStr]
    dry_run: NotRequired[bool]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    multi_attach_enabled: NotRequired[bool]
    throughput: NotRequired[int]
    client_token: NotRequired[str]
    encrypted: NotRequired[bool]
    kms_key_id: NotRequired[str]
