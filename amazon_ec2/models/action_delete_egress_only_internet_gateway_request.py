from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteEgressOnlyInternetGatewayRequest(SdkBaseModel):
    action: Literal["DeleteEgressOnlyInternetGateway"] = Field(
        default="DeleteEgressOnlyInternetGateway", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    egress_only_internet_gateway_id: str = Field(alias="EgressOnlyInternetGatewayId")
    """The ID of the egress-only internet gateway."""


class ActionDeleteEgressOnlyInternetGatewayRequestDict(TypedDict):
    action: Literal["DeleteEgressOnlyInternetGateway"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    egress_only_internet_gateway_id: str
