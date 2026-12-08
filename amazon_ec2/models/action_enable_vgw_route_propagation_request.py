from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionEnableVgwRoutePropagationRequest(SdkBaseModel):
    action: Literal["EnableVgwRoutePropagation"] = Field(default="EnableVgwRoutePropagation", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    gateway_id: str = Field(alias="GatewayId")
    """The ID of the virtual private gateway that is attached to a VPC. The virtual private gateway must be attached to
    the same VPC that the routing tables are associated with."""

    route_table_id: str = Field(alias="RouteTableId")
    """The ID of the route table. The routing table must be associated with the same VPC that the virtual private
    gateway is attached to."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionEnableVgwRoutePropagationRequestDict(TypedDict):
    action: Literal["EnableVgwRoutePropagation"]
    version: Literal["2016-11-15"]
    gateway_id: str
    route_table_id: str
    dry_run: NotRequired[bool]
