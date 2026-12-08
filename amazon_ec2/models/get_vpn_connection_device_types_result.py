from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpn_connection_device_type import VpnConnectionDeviceType, VpnConnectionDeviceTypeDict


class GetVpnConnectionDeviceTypesResult(SdkBaseModel):
    vpn_connection_device_types: Optional[list[VpnConnectionDeviceType]] = Field(
        default=UNSET, alias="VpnConnectionDeviceTypes"
    )
    """List of customer gateway devices that have a sample configuration file available for use."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The NextToken value to include in a future GetVpnConnectionDeviceTypes request. When the results of a
    GetVpnConnectionDeviceTypes request exceed MaxResults, this value can be used to retrieve the next page of results.
    This value is null when there are no more results to return."""


class GetVpnConnectionDeviceTypesResultDict(TypedDict):
    vpn_connection_device_types: NotRequired[list[VpnConnectionDeviceTypeDict]]
    next_token: NotRequired[str]
