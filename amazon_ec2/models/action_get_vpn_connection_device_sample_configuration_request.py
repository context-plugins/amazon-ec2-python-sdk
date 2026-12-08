from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionGetVpnConnectionDeviceSampleConfigurationRequest(SdkBaseModel):
    action: Literal["GetVpnConnectionDeviceSampleConfiguration"] = Field(
        default="GetVpnConnectionDeviceSampleConfiguration", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    vpn_connection_id: str = Field(alias="VpnConnectionId")
    """The VpnConnectionId specifies the Site-to-Site VPN connection used for the sample configuration."""

    vpn_connection_device_type_id: str = Field(alias="VpnConnectionDeviceTypeId")
    """Device identifier provided by the GetVpnConnectionDeviceTypes API."""

    internet_key_exchange_version: Optional[str] = Field(default=UNSET, alias="InternetKeyExchangeVersion")
    """The IKE version to be used in the sample configuration file for your customer gateway device. You can specify one
    of the following versions: ikev1 or ikev2."""

    sample_type: Optional[str] = Field(default=UNSET, alias="SampleType")
    """The type of sample configuration to generate. Valid values are "compatibility" (includes IKEv1) or "recommended"
    (throws UnsupportedOperationException for IKEv1)."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionGetVpnConnectionDeviceSampleConfigurationRequestDict(TypedDict):
    action: Literal["GetVpnConnectionDeviceSampleConfiguration"]
    version: Literal["2016-11-15"]
    vpn_connection_id: str
    vpn_connection_device_type_id: str
    internet_key_exchange_version: NotRequired[str]
    sample_type: NotRequired[str]
    dry_run: NotRequired[bool]
