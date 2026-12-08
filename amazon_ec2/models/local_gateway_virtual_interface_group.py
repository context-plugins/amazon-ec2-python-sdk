from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.configuration_state_amazon_elastic_compute_cloud_local_gateway_virtual_interface_group_api import (
    ConfigurationStateAmazonElasticComputeCloudLocalGatewayVirtualInterfaceGroupApiOrStr,
)
from .tag_model import TagModel, TagModelDict


class LocalGatewayVirtualInterfaceGroup(SdkBaseModel):
    local_gateway_virtual_interface_group_id: Optional[str] = Field(
        default=UNSET, alias="LocalGatewayVirtualInterfaceGroupId"
    )
    """The ID of the virtual interface group."""

    local_gateway_virtual_interface_ids: Optional[list[str]] = Field(
        default=UNSET, alias="LocalGatewayVirtualInterfaceIds"
    )
    """The IDs of the virtual interfaces."""

    local_gateway_id: Optional[str] = Field(default=UNSET, alias="LocalGatewayId")
    """The ID of the local gateway."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the local gateway virtual interface group."""

    local_bgp_asn: Optional[int] = Field(default=UNSET, alias="LocalBgpAsn")
    """The Autonomous System Number(ASN) for the local Border Gateway Protocol (BGP)."""

    local_bgp_asn_extended: Optional[int] = Field(default=UNSET, alias="LocalBgpAsnExtended")
    """The extended 32-bit ASN for the local BGP configuration."""

    local_gateway_virtual_interface_group_arn: Optional[str] = Field(
        default=UNSET, alias="LocalGatewayVirtualInterfaceGroupArn"
    )
    """The Amazon Resource Number (ARN) of the local gateway virtual interface group."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the virtual interface group."""

    configuration_state: Optional[
        ConfigurationStateAmazonElasticComputeCloudLocalGatewayVirtualInterfaceGroupApiOrStr
    ] = Field(default=UNSET, alias="ConfigurationState")
    """The current state of the local gateway virtual interface group."""


class LocalGatewayVirtualInterfaceGroupDict(TypedDict):
    local_gateway_virtual_interface_group_id: NotRequired[str]
    local_gateway_virtual_interface_ids: NotRequired[list[str]]
    local_gateway_id: NotRequired[str]
    owner_id: NotRequired[str]
    local_bgp_asn: NotRequired[int]
    local_bgp_asn_extended: NotRequired[int]
    local_gateway_virtual_interface_group_arn: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    configuration_state: NotRequired[
        ConfigurationStateAmazonElasticComputeCloudLocalGatewayVirtualInterfaceGroupApiOrStr
    ]
