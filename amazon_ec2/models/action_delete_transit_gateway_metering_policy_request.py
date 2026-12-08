from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteTransitGatewayMeteringPolicyRequest(SdkBaseModel):
    action: Literal["DeleteTransitGatewayMeteringPolicy"] = Field(
        default="DeleteTransitGatewayMeteringPolicy", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_metering_policy_id: str = Field(alias="TransitGatewayMeteringPolicyId")
    """The ID of the transit gateway metering policy to delete."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteTransitGatewayMeteringPolicyRequestDict(TypedDict):
    action: Literal["DeleteTransitGatewayMeteringPolicy"]
    version: Literal["2016-11-15"]
    transit_gateway_metering_policy_id: str
    dry_run: NotRequired[bool]
