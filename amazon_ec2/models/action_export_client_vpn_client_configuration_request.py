from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionExportClientVpnClientConfigurationRequest(SdkBaseModel):
    action: Literal["ExportClientVpnClientConfiguration"] = Field(
        default="ExportClientVpnClientConfiguration", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_vpn_endpoint_id: str = Field(alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionExportClientVpnClientConfigurationRequestDict(TypedDict):
    action: Literal["ExportClientVpnClientConfiguration"]
    version: Literal["2016-11-15"]
    client_vpn_endpoint_id: str
    dry_run: NotRequired[bool]
