from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionAcceptTransitGatewayMulticastDomainAssociationsRequest(SdkBaseModel):
    action: Literal["AcceptTransitGatewayMulticastDomainAssociations"] = Field(
        default="AcceptTransitGatewayMulticastDomainAssociations", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_multicast_domain_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayMulticastDomainId")
    """The ID of the transit gateway multicast domain."""

    transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentId")
    """The ID of the transit gateway attachment."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """The IDs of the subnets to associate with the transit gateway multicast domain."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionAcceptTransitGatewayMulticastDomainAssociationsRequestDict(TypedDict):
    action: Literal["AcceptTransitGatewayMulticastDomainAssociations"]
    version: Literal["2016-11-15"]
    transit_gateway_multicast_domain_id: NotRequired[str]
    transit_gateway_attachment_id: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
    dry_run: NotRequired[bool]
