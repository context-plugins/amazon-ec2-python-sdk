from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VpnConnectionDeviceType(SdkBaseModel):
    vpn_connection_device_type_id: Optional[str] = Field(default=UNSET, alias="VpnConnectionDeviceTypeId")
    """Customer gateway device identifier."""

    vendor: Optional[str] = Field(default=UNSET, alias="Vendor")
    """Customer gateway device vendor."""

    platform: Optional[str] = Field(default=UNSET, alias="Platform")
    """Customer gateway device platform."""

    software: Optional[str] = Field(default=UNSET, alias="Software")
    """Customer gateway device software version."""


class VpnConnectionDeviceTypeDict(TypedDict):
    vpn_connection_device_type_id: NotRequired[str]
    vendor: NotRequired[str]
    platform: NotRequired[str]
    software: NotRequired[str]
