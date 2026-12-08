from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .launch_template_ebs_block_device import LaunchTemplateEbsBlockDevice, LaunchTemplateEbsBlockDeviceDict


class LaunchTemplateBlockDeviceMapping(SdkBaseModel):
    device_name: Optional[str] = Field(default=UNSET, alias="DeviceName")
    """The device name."""

    virtual_name: Optional[str] = Field(default=UNSET, alias="VirtualName")
    """The virtual device name (ephemeralN)."""

    ebs: Optional[LaunchTemplateEbsBlockDevice] = Field(default=UNSET, alias="Ebs")
    no_device: Optional[str] = Field(default=UNSET, alias="NoDevice")
    """To omit the device from the block device mapping, specify an empty string."""


class LaunchTemplateBlockDeviceMappingDict(TypedDict):
    device_name: NotRequired[str]
    virtual_name: NotRequired[str]
    ebs: NotRequired[LaunchTemplateEbsBlockDeviceDict]
    no_device: NotRequired[str]
