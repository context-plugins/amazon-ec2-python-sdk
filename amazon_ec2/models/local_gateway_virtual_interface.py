from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.configuration_state import ConfigurationStateOrStr
from .tag_model import TagModel, TagModelDict


class LocalGatewayVirtualInterface(SdkBaseModel):
    local_gateway_virtual_interface_id: Optional[str] = Field(default=UNSET, alias="LocalGatewayVirtualInterfaceId")
    """The ID of the virtual interface."""

    local_gateway_id: Optional[str] = Field(default=UNSET, alias="LocalGatewayId")
    """The ID of the local gateway."""

    local_gateway_virtual_interface_group_id: Optional[str] = Field(
        default=UNSET, alias="LocalGatewayVirtualInterfaceGroupId"
    )
    """The ID of the local gateway virtual interface group."""

    local_gateway_virtual_interface_arn: Optional[str] = Field(default=UNSET, alias="LocalGatewayVirtualInterfaceArn")
    """The Amazon Resource Number (ARN) of the local gateway virtual interface."""

    outpost_lag_id: Optional[str] = Field(default=UNSET, alias="OutpostLagId")
    """The Outpost LAG ID."""

    vlan: Optional[int] = Field(default=UNSET, alias="Vlan")
    """The ID of the VLAN."""

    local_address: Optional[str] = Field(default=UNSET, alias="LocalAddress")
    """The local address."""

    peer_address: Optional[str] = Field(default=UNSET, alias="PeerAddress")
    """The peer address."""

    local_bgp_asn: Optional[int] = Field(default=UNSET, alias="LocalBgpAsn")
    """The Border Gateway Protocol (BGP) Autonomous System Number (ASN) of the local gateway."""

    peer_bgp_asn: Optional[int] = Field(default=UNSET, alias="PeerBgpAsn")
    """The peer BGP ASN."""

    peer_bgp_asn_extended: Optional[int] = Field(default=UNSET, alias="PeerBgpAsnExtended")
    """The extended 32-bit ASN of the BGP peer for use with larger ASN values."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the local gateway virtual interface."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the virtual interface."""

    configuration_state: Optional[ConfigurationStateOrStr] = Field(default=UNSET, alias="ConfigurationState")
    """The current state of the local gateway virtual interface."""


class LocalGatewayVirtualInterfaceDict(TypedDict):
    local_gateway_virtual_interface_id: NotRequired[str]
    local_gateway_id: NotRequired[str]
    local_gateway_virtual_interface_group_id: NotRequired[str]
    local_gateway_virtual_interface_arn: NotRequired[str]
    outpost_lag_id: NotRequired[str]
    vlan: NotRequired[int]
    local_address: NotRequired[str]
    peer_address: NotRequired[str]
    local_bgp_asn: NotRequired[int]
    peer_bgp_asn: NotRequired[int]
    peer_bgp_asn_extended: NotRequired[int]
    owner_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    configuration_state: NotRequired[ConfigurationStateOrStr]
