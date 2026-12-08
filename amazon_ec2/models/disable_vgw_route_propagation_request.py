from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisableVgwRoutePropagationRequest(SdkBaseModel):
    gateway_id: str = Field(alias="GatewayId")
    """The ID of the virtual private gateway."""

    route_table_id: str = Field(alias="RouteTableId")
    """The ID of the route table."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DisableVgwRoutePropagationRequestDict(TypedDict):
    gateway_id: str
    route_table_id: str
    dry_run: NotRequired[bool]
