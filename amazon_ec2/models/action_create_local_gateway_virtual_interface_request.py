from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateLocalGatewayVirtualInterfaceRequest(SdkBaseModel):
    action: Literal["CreateLocalGatewayVirtualInterface"] = Field(
        default="CreateLocalGatewayVirtualInterface", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    local_gateway_virtual_interface_group_id: str = Field(alias="LocalGatewayVirtualInterfaceGroupId")
    """The ID of the local gateway virtual interface group."""

    outpost_lag_id: str = Field(alias="OutpostLagId")
    """References the Link Aggregation Group (LAG) that connects the Outpost to on-premises network devices."""

    vlan: int = Field(alias="Vlan")
    """The virtual local area network (VLAN) used for the local gateway virtual interface."""

    local_address: str = Field(alias="LocalAddress")
    """The IP address assigned to the local gateway virtual interface on the Outpost side. Only IPv4 is supported."""

    peer_address: str = Field(alias="PeerAddress")
    """The peer IP address for the local gateway virtual interface. Only IPv4 is supported."""

    peer_bgp_asn: Optional[int] = Field(default=UNSET, alias="PeerBgpAsn")
    """The Autonomous System Number (ASN) of the Border Gateway Protocol (BGP) peer."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to a resource when the local gateway virtual interface is being created."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    peer_bgp_asn_extended: Optional[int] = Field(default=UNSET, alias="PeerBgpAsnExtended")
    """The extended 32-bit ASN of the BGP peer for use with larger ASN values."""


class ActionCreateLocalGatewayVirtualInterfaceRequestDict(TypedDict):
    action: Literal["CreateLocalGatewayVirtualInterface"]
    version: Literal["2016-11-15"]
    local_gateway_virtual_interface_group_id: str
    outpost_lag_id: str
    vlan: int
    local_address: str
    peer_address: str
    peer_bgp_asn: NotRequired[int]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
    peer_bgp_asn_extended: NotRequired[int]
