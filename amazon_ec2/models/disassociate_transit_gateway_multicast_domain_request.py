from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisassociateTransitGatewayMulticastDomainRequest(SdkBaseModel):
    transit_gateway_multicast_domain_id: str = Field(alias="TransitGatewayMulticastDomainId")
    """The ID of the transit gateway multicast domain."""

    transit_gateway_attachment_id: str = Field(alias="TransitGatewayAttachmentId")
    """The ID of the attachment."""

    subnet_ids: list[str] = Field(alias="SubnetIds")
    """The IDs of the subnets;"""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DisassociateTransitGatewayMulticastDomainRequestDict(TypedDict):
    transit_gateway_multicast_domain_id: str
    transit_gateway_attachment_id: str
    subnet_ids: list[str]
    dry_run: NotRequired[bool]
