from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDisableVgwRoutePropagationRequest(SdkBaseModel):
    action: Literal["DisableVgwRoutePropagation"] = Field(default="DisableVgwRoutePropagation", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    gateway_id: str = Field(alias="GatewayId")
    """The ID of the virtual private gateway."""

    route_table_id: str = Field(alias="RouteTableId")
    """The ID of the route table."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDisableVgwRoutePropagationRequestDict(TypedDict):
    action: Literal["DisableVgwRoutePropagation"]
    version: Literal["2016-11-15"]
    gateway_id: str
    route_table_id: str
    dry_run: NotRequired[bool]
