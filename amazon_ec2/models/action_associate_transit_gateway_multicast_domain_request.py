from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionAssociateTransitGatewayMulticastDomainRequest(SdkBaseModel):
    action: Literal["AssociateTransitGatewayMulticastDomain"] = Field(
        default="AssociateTransitGatewayMulticastDomain", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_multicast_domain_id: str = Field(alias="TransitGatewayMulticastDomainId")
    """The ID of the transit gateway multicast domain."""

    transit_gateway_attachment_id: str = Field(alias="TransitGatewayAttachmentId")
    """The ID of the transit gateway attachment to associate with the transit gateway multicast domain."""

    subnet_ids: list[str] = Field(alias="SubnetIds")
    """The IDs of the subnets to associate with the transit gateway multicast domain."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionAssociateTransitGatewayMulticastDomainRequestDict(TypedDict):
    action: Literal["AssociateTransitGatewayMulticastDomain"]
    version: Literal["2016-11-15"]
    transit_gateway_multicast_domain_id: str
    transit_gateway_attachment_id: str
    subnet_ids: list[str]
    dry_run: NotRequired[bool]
