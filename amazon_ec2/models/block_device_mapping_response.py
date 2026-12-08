from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ebs_block_device_response import EbsBlockDeviceResponse, EbsBlockDeviceResponseDict


class BlockDeviceMappingResponse(SdkBaseModel):
    device_name: Optional[str] = Field(default=UNSET, alias="DeviceName")
    """The device name (for example, /dev/sdh or xvdh)."""

    virtual_name: Optional[str] = Field(default=UNSET, alias="VirtualName")
    """The virtual device name."""

    ebs: Optional[EbsBlockDeviceResponse] = Field(default=UNSET, alias="Ebs")
    no_device: Optional[str] = Field(default=UNSET, alias="NoDevice")
    """Suppresses the specified device included in the block device mapping."""


class BlockDeviceMappingResponseDict(TypedDict):
    device_name: NotRequired[str]
    virtual_name: NotRequired[str]
    ebs: NotRequired[EbsBlockDeviceResponseDict]
    no_device: NotRequired[str]
