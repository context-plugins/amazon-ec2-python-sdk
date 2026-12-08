from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest(SdkBaseModel):
    action: Literal["CreateLocalGatewayRouteTableVirtualInterfaceGroupAssociation"] = Field(
        default="CreateLocalGatewayRouteTableVirtualInterfaceGroupAssociation", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    local_gateway_route_table_id: str = Field(alias="LocalGatewayRouteTableId")
    """The ID of the local gateway route table."""

    local_gateway_virtual_interface_group_id: str = Field(alias="LocalGatewayVirtualInterfaceGroupId")
    """The ID of the local gateway route table virtual interface group association."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags assigned to the local gateway route table virtual interface group association."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict(TypedDict):
    action: Literal["CreateLocalGatewayRouteTableVirtualInterfaceGroupAssociation"]
    version: Literal["2016-11-15"]
    local_gateway_route_table_id: str
    local_gateway_virtual_interface_group_id: str
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
