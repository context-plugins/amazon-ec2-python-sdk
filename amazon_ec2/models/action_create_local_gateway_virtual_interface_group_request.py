from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateLocalGatewayVirtualInterfaceGroupRequest(SdkBaseModel):
    action: Literal["CreateLocalGatewayVirtualInterfaceGroup"] = Field(
        default="CreateLocalGatewayVirtualInterfaceGroup", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    local_gateway_id: str = Field(alias="LocalGatewayId")
    """The ID of the local gateway."""

    local_bgp_asn: Optional[int] = Field(default=UNSET, alias="LocalBgpAsn")
    """The Autonomous System Number(ASN) for the local Border Gateway Protocol (BGP)."""

    local_bgp_asn_extended: Optional[int] = Field(default=UNSET, alias="LocalBgpAsnExtended")
    """The extended 32-bit ASN for the local BGP configuration."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the local gateway virtual interface group when the resource is being created."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateLocalGatewayVirtualInterfaceGroupRequestDict(TypedDict):
    action: Literal["CreateLocalGatewayVirtualInterfaceGroup"]
    version: Literal["2016-11-15"]
    local_gateway_id: str
    local_bgp_asn: NotRequired[int]
    local_bgp_asn_extended: NotRequired[int]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
