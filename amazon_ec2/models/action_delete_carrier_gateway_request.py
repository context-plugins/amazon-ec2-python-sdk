from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteCarrierGatewayRequest(SdkBaseModel):
    action: Literal["DeleteCarrierGateway"] = Field(default="DeleteCarrierGateway", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    carrier_gateway_id: str = Field(alias="CarrierGatewayId")
    """The ID of the carrier gateway."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteCarrierGatewayRequestDict(TypedDict):
    action: Literal["DeleteCarrierGateway"]
    version: Literal["2016-11-15"]
    carrier_gateway_id: str
    dry_run: NotRequired[bool]
