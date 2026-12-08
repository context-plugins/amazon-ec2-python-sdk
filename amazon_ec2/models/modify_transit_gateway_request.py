from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .modify_transit_gateway_options import ModifyTransitGatewayOptions, ModifyTransitGatewayOptionsDict


class ModifyTransitGatewayRequest(SdkBaseModel):
    transit_gateway_id: str = Field(alias="TransitGatewayId")
    """The ID of the transit gateway."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the transit gateway."""

    options: Optional[ModifyTransitGatewayOptions] = Field(default=UNSET, alias="Options")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ModifyTransitGatewayRequestDict(TypedDict):
    transit_gateway_id: str
    description: NotRequired[str]
    options: NotRequired[ModifyTransitGatewayOptionsDict]
    dry_run: NotRequired[bool]
