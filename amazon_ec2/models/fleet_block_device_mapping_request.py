from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fleet_ebs_block_device_request import FleetEbsBlockDeviceRequest, FleetEbsBlockDeviceRequestDict


class FleetBlockDeviceMappingRequest(SdkBaseModel):
    device_name: Optional[str] = Field(default=UNSET, alias="DeviceName")
    """The device name (for example, /dev/sdh or xvdh)."""

    virtual_name: Optional[str] = Field(default=UNSET, alias="VirtualName")
    """The virtual device name (ephemeralN). Instance store volumes are numbered starting from 0. An instance type with
    2 available instance store volumes can specify mappings for ephemeral0 and ephemeral1. The number of available
    instance store volumes depends on the instance type. After you connect to the instance, you must mount the volume.
    NVMe instance store volumes are automatically enumerated and assigned a device name. Including them in your block
    device mapping has no effect. Constraints: For M3 instances, you must specify instance store volumes in the block
    device mapping for the instance."""

    ebs: Optional[FleetEbsBlockDeviceRequest] = Field(default=UNSET, alias="Ebs")
    no_device: Optional[str] = Field(default=UNSET, alias="NoDevice")
    """To omit the device from the block device mapping, specify an empty string. When this property is specified, the
    device is removed from the block device mapping regardless of the assigned value."""


class FleetBlockDeviceMappingRequestDict(TypedDict):
    device_name: NotRequired[str]
    virtual_name: NotRequired[str]
    ebs: NotRequired[FleetEbsBlockDeviceRequestDict]
    no_device: NotRequired[str]
