from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetVpnConnectionDeviceSampleConfigurationResult(SdkBaseModel):
    vpn_connection_device_sample_configuration: Optional[str] = Field(
        default=UNSET, alias="VpnConnectionDeviceSampleConfiguration"
    )
    """Sample configuration file for the specified customer gateway device."""


class GetVpnConnectionDeviceSampleConfigurationResultDict(TypedDict):
    vpn_connection_device_sample_configuration: NotRequired[str]
