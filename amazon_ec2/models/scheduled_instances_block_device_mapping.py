from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scheduled_instances_ebs import ScheduledInstancesEbs, ScheduledInstancesEbsDict


class ScheduledInstancesBlockDeviceMapping(SdkBaseModel):
    device_name: Optional[str] = Field(default=UNSET, alias="DeviceName")
    """The device name (for example, /dev/sdh or xvdh)."""

    ebs: Optional[ScheduledInstancesEbs] = Field(default=UNSET, alias="Ebs")
    no_device: Optional[str] = Field(default=UNSET, alias="NoDevice")
    """To omit the device from the block device mapping, specify an empty string."""

    virtual_name: Optional[str] = Field(default=UNSET, alias="VirtualName")
    """The virtual device name (ephemeralN). Instance store volumes are numbered starting from 0. An instance type with
    two available instance store volumes can specify mappings for ephemeral0 and ephemeral1. The number of available
    instance store volumes depends on the instance type. After you connect to the instance, you must mount the volume.
    Constraints: For M3 instances, you must specify instance store volumes in the block device mapping for the instance.
    When you launch an M3 instance, we ignore any instance store volumes specified in the block device mapping for the
    AMI."""


class ScheduledInstancesBlockDeviceMappingDict(TypedDict):
    device_name: NotRequired[str]
    ebs: NotRequired[ScheduledInstancesEbsDict]
    no_device: NotRequired[str]
    virtual_name: NotRequired[str]
