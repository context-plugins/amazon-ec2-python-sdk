from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.protocol_amazon_elastic_compute_cloud_transit_gateway_connect_api import (
    ProtocolAmazonElasticComputeCloudTransitGatewayConnectApiOrStr,
)
from .transit_gateway_attachment_bgp_configuration import (
    TransitGatewayAttachmentBgpConfiguration,
    TransitGatewayAttachmentBgpConfigurationDict,
)


class TransitGatewayConnectPeerConfiguration(SdkBaseModel):
    transit_gateway_address: Optional[str] = Field(default=UNSET, alias="TransitGatewayAddress")
    """The Connect peer IP address on the transit gateway side of the tunnel."""

    peer_address: Optional[str] = Field(default=UNSET, alias="PeerAddress")
    """The Connect peer IP address on the appliance side of the tunnel."""

    inside_cidr_blocks: Optional[list[str]] = Field(default=UNSET, alias="InsideCidrBlocks")
    """The range of interior BGP peer IP addresses."""

    protocol: Optional[ProtocolAmazonElasticComputeCloudTransitGatewayConnectApiOrStr] = Field(
        default=UNSET, alias="Protocol"
    )
    """The tunnel protocol."""

    bgp_configurations: Optional[list[TransitGatewayAttachmentBgpConfiguration]] = Field(
        default=UNSET, alias="BgpConfigurations"
    )
    """The BGP configuration details."""


class TransitGatewayConnectPeerConfigurationDict(TypedDict):
    transit_gateway_address: NotRequired[str]
    peer_address: NotRequired[str]
    inside_cidr_blocks: NotRequired[list[str]]
    protocol: NotRequired[ProtocolAmazonElasticComputeCloudTransitGatewayConnectApiOrStr]
    bgp_configurations: NotRequired[list[TransitGatewayAttachmentBgpConfigurationDict]]
