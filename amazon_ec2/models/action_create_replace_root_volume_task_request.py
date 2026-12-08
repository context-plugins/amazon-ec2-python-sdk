from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateReplaceRootVolumeTaskRequest(SdkBaseModel):
    action: Literal["CreateReplaceRootVolumeTask"] = Field(default="CreateReplaceRootVolumeTask", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance for which to replace the root volume."""

    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The ID of the snapshot from which to restore the replacement root volume. The specified snapshot must be a
    snapshot that you previously created from the original root volume. If you want to restore the replacement root
    volume to the initial launch state, if you want to restore the replacement root volume from an AMI, or if you want
    to replace the root volume with a specified volume, omit this parameter."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier you provide to ensure the idempotency of the request. If you do not specify a
    client token, a randomly generated token is used for the request to ensure idempotency. For more information, see
    Ensuring idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the root volume replacement task."""

    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the AMI to use to restore the root volume. The specified AMI must have the same product code, billing
    information, architecture type, and virtualization type as that of the instance. If you want to restore the
    replacement volume from a specific snapshot, if you want to restore it to its launch state, or if you want to
    replace the root volume with a specified volume, omit this parameter."""

    delete_replaced_root_volume: Optional[bool] = Field(default=UNSET, alias="DeleteReplacedRootVolume")
    """Indicates whether to automatically delete the original root volume after the root volume replacement task
    completes. To delete the original root volume, specify true. If you choose to keep the original root volume after
    the replacement task completes, you must manually delete it when you no longer need it."""

    volume_initialization_rate: Optional[int] = Field(default=UNSET, alias="VolumeInitializationRate")
    """Specifies the Amazon EBS Provisioned Rate for Volume Initialization (volume initialization rate), in MiB/s, at
    which to download the snapshot blocks from Amazon S3 to the replacement root volume. This is also known as volume
    initialization. Specifying a volume initialization rate ensures that the volume is initialized at a predictable and
    consistent rate after creation. Omit this parameter if: You want to create the volume using fast snapshot restore.
    You must specify a snapshot that is enabled for fast snapshot restore. In this case, the volume is fully initialized
    at creation. If you specify"""

    volume_id: Optional[str] = Field(default=UNSET, alias="VolumeId")
    """The ID of the volume to use as the replacement root volume. The specified volume must be in the same Availability
    Zone as the instance, must be in the available state, and must not be attached to an instance. If the original root
    volume is encrypted, the specified volume must also be encrypted. If you want to restore the replacement root volume
    from a specific snapshot, an AMI, or to its launch state, omit this parameter."""


class ActionCreateReplaceRootVolumeTaskRequestDict(TypedDict):
    action: Literal["CreateReplaceRootVolumeTask"]
    version: Literal["2016-11-15"]
    instance_id: str
    snapshot_id: NotRequired[str]
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    image_id: NotRequired[str]
    delete_replaced_root_volume: NotRequired[bool]
    volume_initialization_rate: NotRequired[int]
    volume_id: NotRequired[str]
