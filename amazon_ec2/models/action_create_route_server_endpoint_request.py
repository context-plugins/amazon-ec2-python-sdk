from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateRouteServerEndpointRequest(SdkBaseModel):
    action: Literal["CreateRouteServerEndpoint"] = Field(default="CreateRouteServerEndpoint", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    route_server_id: str = Field(alias="RouteServerId")
    """The ID of the route server for which to create an endpoint."""

    subnet_id: str = Field(alias="SubnetId")
    """The ID of the subnet in which to create the route server endpoint."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier to ensure idempotency of the request."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the route server endpoint during creation."""


class ActionCreateRouteServerEndpointRequestDict(TypedDict):
    action: Literal["CreateRouteServerEndpoint"]
    version: Literal["2016-11-15"]
    route_server_id: str
    subnet_id: str
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
