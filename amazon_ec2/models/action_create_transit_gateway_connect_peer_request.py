from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict
from .transit_gateway_connect_request_bgp_options import (
    TransitGatewayConnectRequestBgpOptions,
    TransitGatewayConnectRequestBgpOptionsDict,
)


class ActionCreateTransitGatewayConnectPeerRequest(SdkBaseModel):
    action: Literal["CreateTransitGatewayConnectPeer"] = Field(
        default="CreateTransitGatewayConnectPeer", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_attachment_id: str = Field(alias="TransitGatewayAttachmentId")
    """The ID of the Connect attachment."""

    transit_gateway_address: Optional[str] = Field(default=UNSET, alias="TransitGatewayAddress")
    """The peer IP address (GRE outer IP address) on the transit gateway side of the Connect peer, which must be
    specified from a transit gateway CIDR block. If not specified, Amazon automatically assigns the first available IP
    address from the transit gateway CIDR block."""

    peer_address: str = Field(alias="PeerAddress")
    """The peer IP address (GRE outer IP address) on the appliance side of the Connect peer."""

    bgp_options: Optional[TransitGatewayConnectRequestBgpOptions] = Field(default=UNSET, alias="BgpOptions")
    inside_cidr_blocks: list[str] = Field(alias="InsideCidrBlocks")
    """The range of inside IP addresses that are used for BGP peering. You must specify a size /29 IPv4 CIDR block from
    the 169.254.0.0/16 range. The first address from the range must be configured on the appliance as the BGP IP
    address. You can also optionally specify a size /125 IPv6 CIDR block from the fd00::/8 range."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the Connect peer."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateTransitGatewayConnectPeerRequestDict(TypedDict):
    action: Literal["CreateTransitGatewayConnectPeer"]
    version: Literal["2016-11-15"]
    transit_gateway_attachment_id: str
    transit_gateway_address: NotRequired[str]
    peer_address: str
    bgp_options: NotRequired[TransitGatewayConnectRequestBgpOptionsDict]
    inside_cidr_blocks: list[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
