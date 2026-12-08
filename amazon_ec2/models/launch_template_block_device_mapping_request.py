from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .launch_template_ebs_block_device_request import (
    LaunchTemplateEbsBlockDeviceRequest,
    LaunchTemplateEbsBlockDeviceRequestDict,
)


class LaunchTemplateBlockDeviceMappingRequest(SdkBaseModel):
    device_name: Optional[str] = Field(default=UNSET, alias="DeviceName")
    """The device name (for example, /dev/sdh or xvdh)."""

    virtual_name: Optional[str] = Field(default=UNSET, alias="VirtualName")
    """The virtual device name (ephemeralN). Instance store volumes are numbered starting from 0. An instance type with
    2 available instance store volumes can specify mappings for ephemeral0 and ephemeral1. The number of available
    instance store volumes depends on the instance type. After you connect to the instance, you must mount the
    volume."""

    ebs: Optional[LaunchTemplateEbsBlockDeviceRequest] = Field(default=UNSET, alias="Ebs")
    no_device: Optional[str] = Field(default=UNSET, alias="NoDevice")
    """To omit the device from the block device mapping, specify an empty string."""


class LaunchTemplateBlockDeviceMappingRequestDict(TypedDict):
    device_name: NotRequired[str]
    virtual_name: NotRequired[str]
    ebs: NotRequired[LaunchTemplateEbsBlockDeviceRequestDict]
    no_device: NotRequired[str]
