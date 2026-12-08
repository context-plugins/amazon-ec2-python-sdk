from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisassociateClientVpnTargetNetworkRequest(SdkBaseModel):
    client_vpn_endpoint_id: str = Field(alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint from which to disassociate the target network."""

    association_id: str = Field(alias="AssociationId")
    """The ID of the target network association."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DisassociateClientVpnTargetNetworkRequestDict(TypedDict):
    client_vpn_endpoint_id: str
    association_id: str
    dry_run: NotRequired[bool]
