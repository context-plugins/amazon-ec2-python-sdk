from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteTransitGatewayPolicyTableRequest(SdkBaseModel):
    action: Literal["DeleteTransitGatewayPolicyTable"] = Field(
        default="DeleteTransitGatewayPolicyTable", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_policy_table_id: str = Field(alias="TransitGatewayPolicyTableId")
    """The transit gateway policy table to delete."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteTransitGatewayPolicyTableRequestDict(TypedDict):
    action: Literal["DeleteTransitGatewayPolicyTable"]
    version: Literal["2016-11-15"]
    transit_gateway_policy_table_id: str
    dry_run: NotRequired[bool]
