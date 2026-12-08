from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .block_device_mapping import BlockDeviceMapping, BlockDeviceMappingDict
from .enums.boot_mode_override import BootModeOverrideOrStr
from .enums.snapshot_location import SnapshotLocationOrStr
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateImageRequest(SdkBaseModel):
    action: Literal["CreateImage"] = Field(default="CreateImage", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the AMI and snapshots on creation. You can tag the AMI, the snapshots, or both. To tag the
    AMI, the value for ResourceType must be image. To tag the snapshots that are created of the root volume and of other
    Amazon EBS volumes that are attached to the instance, the value for ResourceType must be snapshot. The same tag is
    applied to all of the snapshots that are created. If you specify other values for ResourceType, the request fails.
    To tag an AMI or snapshot after it has been created, see CreateTags."""

    snapshot_location: Optional[SnapshotLocationOrStr] = Field(default=UNSET, alias="SnapshotLocation")
    """Only supported for instances in Local Zones and for instances on Outposts that support local snapshots. If the
    source instance is not in one of these locations, omit this parameter. The Amazon S3 location where the snapshots
    will be stored. To create local snapshots in the same Local Zone or on the same Outpost as the source instance,
    specify local. To create regional snapshots in the parent Region of the Local Zone or Outpost, specify regional. If
    the source instance is in a Local Zone and you omit this parameter, regional snapshots are created in the parent
    Region of the Local Zone. If the s"""

    boot_mode_override: Optional[BootModeOverrideOrStr] = Field(default=UNSET, alias="BootModeOverride")
    """The boot mode of the new image, which overrides the default boot mode. By default, if you do not specify this
    parameter, the new image inherits the boot-mode from the source instance. A value of uefi indicates that the image
    only supports UEFI boot mode. You can specify this parameter only if the current-instance-boot-mode of the source
    instance is uefi. To find the boot-mode or current-instance-boot-mode of an instance, see DescribeInstances. The
    operating system contained in the AMI must be configured to support the specified boot mode. For more information,
    see Instance launch behavior with"""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance."""

    name: str = Field(alias="Name")
    """A name for the new image. Constraints: 3-128 alphanumeric characters, parentheses (()), square brackets ([]),
    spaces ( ), periods (.), slashes (/), dashes (-), single quotes ('), at-signs (@), or underscores(_)"""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the new image."""

    no_reboot: Optional[bool] = Field(default=UNSET, alias="NoReboot")
    """Indicates whether or not the instance should be automatically rebooted before creating the image. Specify one of
    the following values: true - The instance is not rebooted before creating the image. This creates crash-consistent
    snapshots that include only the data that has been written to the volumes at the time the snapshots are created.
    Buffered data and data in memory that has not yet been written to the volumes is not included in the snapshots.
    false - The instance is rebooted before creating the image. This ensures that all buffered data and data in memory
    is written to the volumes before"""

    block_device_mappings: Optional[list[BlockDeviceMapping]] = Field(default=UNSET, alias="BlockDeviceMappings")
    """The block device mappings. When using the CreateImage action: You can't change the volume size using the
    VolumeSize parameter. If you want a different volume size, you must first change the volume size of the source
    instance. You can't modify the encryption status of existing volumes or snapshots. To create an AMI with volumes or
    snapshots that have a different encryption status (for example, where the source volume and snapshots are
    unencrypted, and you want to create an AMI with encrypted volumes or snapshots), copy the image instead. The only
    option that can be changed for existing mappings"""


class ActionCreateImageRequestDict(TypedDict):
    action: Literal["CreateImage"]
    version: Literal["2016-11-15"]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    snapshot_location: NotRequired[SnapshotLocationOrStr]
    boot_mode_override: NotRequired[BootModeOverrideOrStr]
    dry_run: NotRequired[bool]
    instance_id: str
    name: str
    description: NotRequired[str]
    no_reboot: NotRequired[bool]
    block_device_mappings: NotRequired[list[BlockDeviceMappingDict]]
