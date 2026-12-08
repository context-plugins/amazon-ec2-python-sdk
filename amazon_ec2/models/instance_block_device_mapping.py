from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ebs_instance_block_device import EbsInstanceBlockDevice, EbsInstanceBlockDeviceDict


class InstanceBlockDeviceMapping(SdkBaseModel):
    device_name: Optional[str] = Field(default=UNSET, alias="DeviceName")
    """The device name."""

    ebs: Optional[EbsInstanceBlockDevice] = Field(default=UNSET, alias="Ebs")


class InstanceBlockDeviceMappingDict(TypedDict):
    device_name: NotRequired[str]
    ebs: NotRequired[EbsInstanceBlockDeviceDict]
