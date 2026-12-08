from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ebs_instance_block_device_specification import (
    EbsInstanceBlockDeviceSpecification,
    EbsInstanceBlockDeviceSpecificationDict,
)


class InstanceBlockDeviceMappingSpecification(SdkBaseModel):
    device_name: Optional[str] = Field(default=UNSET, alias="DeviceName")
    """The device name. For available device names, see Device names for volumes."""

    ebs: Optional[EbsInstanceBlockDeviceSpecification] = Field(default=UNSET, alias="Ebs")
    virtual_name: Optional[str] = Field(default=UNSET, alias="VirtualName")
    """The virtual device name."""

    no_device: Optional[str] = Field(default=UNSET, alias="NoDevice")
    """Suppresses the specified device included in the block device mapping."""


class InstanceBlockDeviceMappingSpecificationDict(TypedDict):
    device_name: NotRequired[str]
    ebs: NotRequired[EbsInstanceBlockDeviceSpecificationDict]
    virtual_name: NotRequired[str]
    no_device: NotRequired[str]
