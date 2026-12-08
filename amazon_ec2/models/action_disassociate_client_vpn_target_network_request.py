from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDisassociateClientVpnTargetNetworkRequest(SdkBaseModel):
    action: Literal["DisassociateClientVpnTargetNetwork"] = Field(
        default="DisassociateClientVpnTargetNetwork", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_vpn_endpoint_id: str = Field(alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint from which to disassociate the target network."""

    association_id: str = Field(alias="AssociationId")
    """The ID of the target network association."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDisassociateClientVpnTargetNetworkRequestDict(TypedDict):
    action: Literal["DisassociateClientVpnTargetNetwork"]
    version: Literal["2016-11-15"]
    client_vpn_endpoint_id: str
    association_id: str
    dry_run: NotRequired[bool]
