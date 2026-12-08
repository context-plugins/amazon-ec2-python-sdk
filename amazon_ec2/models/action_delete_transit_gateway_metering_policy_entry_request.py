from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteTransitGatewayMeteringPolicyEntryRequest(SdkBaseModel):
    action: Literal["DeleteTransitGatewayMeteringPolicyEntry"] = Field(
        default="DeleteTransitGatewayMeteringPolicyEntry", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_metering_policy_id: str = Field(alias="TransitGatewayMeteringPolicyId")
    """The ID of the transit gateway metering policy containing the entry to delete."""

    policy_rule_number: int = Field(alias="PolicyRuleNumber")
    """The rule number of the metering policy entry to delete."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteTransitGatewayMeteringPolicyEntryRequestDict(TypedDict):
    action: Literal["DeleteTransitGatewayMeteringPolicyEntry"]
    version: Literal["2016-11-15"]
    transit_gateway_metering_policy_id: str
    policy_rule_number: int
    dry_run: NotRequired[bool]
