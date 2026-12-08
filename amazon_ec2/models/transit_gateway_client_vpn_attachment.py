from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_transit_gateway_client_vpn_attachment_api import (
    StateAmazonElasticComputeCloudTransitGatewayClientVpnAttachmentApiOrStr,
)


class TransitGatewayClientVpnAttachment(SdkBaseModel):
    transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentId")
    """The ID of the Transit Gateway attachment."""

    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of the Transit Gateway."""

    client_vpn_endpoint_id: Optional[str] = Field(default=UNSET, alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint."""

    client_vpn_owner_id: Optional[str] = Field(default=UNSET, alias="ClientVpnOwnerId")
    """The ID of the Amazon Web Services account that owns the Client VPN endpoint."""

    state: Optional[StateAmazonElasticComputeCloudTransitGatewayClientVpnAttachmentApiOrStr] = Field(
        default=UNSET, alias="State"
    )
    """The state of the Transit Gateway attachment."""

    creation_time: Optional[str] = Field(default=UNSET, alias="CreationTime")
    """The date and time the Transit Gateway attachment was created."""


class TransitGatewayClientVpnAttachmentDict(TypedDict):
    transit_gateway_attachment_id: NotRequired[str]
    transit_gateway_id: NotRequired[str]
    client_vpn_endpoint_id: NotRequired[str]
    client_vpn_owner_id: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudTransitGatewayClientVpnAttachmentApiOrStr]
    creation_time: NotRequired[str]
