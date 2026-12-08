from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PciId(SdkBaseModel):
    device_id: Optional[str] = Field(default=UNSET, alias="DeviceId")
    """The ID of the device."""

    vendor_id: Optional[str] = Field(default=UNSET, alias="VendorId")
    """The ID of the vendor."""

    subsystem_id: Optional[str] = Field(default=UNSET, alias="SubsystemId")
    """The ID of the subsystem."""

    subsystem_vendor_id: Optional[str] = Field(default=UNSET, alias="SubsystemVendorId")
    """The ID of the vendor for the subsystem."""


class PciIdDict(TypedDict):
    device_id: NotRequired[str]
    vendor_id: NotRequired[str]
    subsystem_id: NotRequired[str]
    subsystem_vendor_id: NotRequired[str]
