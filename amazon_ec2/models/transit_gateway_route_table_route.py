from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TransitGatewayRouteTableRoute(SdkBaseModel):
    destination_cidr: Optional[str] = Field(default=UNSET, alias="DestinationCidr")
    """The CIDR block used for destination matches."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """The state of the route."""

    route_origin: Optional[str] = Field(default=UNSET, alias="RouteOrigin")
    """The route origin. The following are the possible values: static propagated"""

    prefix_list_id: Optional[str] = Field(default=UNSET, alias="PrefixListId")
    """The ID of the prefix list."""

    attachment_id: Optional[str] = Field(default=UNSET, alias="AttachmentId")
    """The ID of the route attachment."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the resource for the route attachment."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The resource type for the route attachment."""


class TransitGatewayRouteTableRouteDict(TypedDict):
    destination_cidr: NotRequired[str]
    state: NotRequired[str]
    route_origin: NotRequired[str]
    prefix_list_id: NotRequired[str]
    attachment_id: NotRequired[str]
    resource_id: NotRequired[str]
    resource_type: NotRequired[str]
