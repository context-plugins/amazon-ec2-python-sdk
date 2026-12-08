from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteTransitGatewayMulticastDomainRequest(SdkBaseModel):
    action: Literal["DeleteTransitGatewayMulticastDomain"] = Field(
        default="DeleteTransitGatewayMulticastDomain", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_multicast_domain_id: str = Field(alias="TransitGatewayMulticastDomainId")
    """The ID of the transit gateway multicast domain."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteTransitGatewayMulticastDomainRequestDict(TypedDict):
    action: Literal["DeleteTransitGatewayMulticastDomain"]
    version: Literal["2016-11-15"]
    transit_gateway_multicast_domain_id: str
    dry_run: NotRequired[bool]
