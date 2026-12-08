from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionAssociateTransitGatewayPolicyTableRequest(SdkBaseModel):
    action: Literal["AssociateTransitGatewayPolicyTable"] = Field(
        default="AssociateTransitGatewayPolicyTable", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_policy_table_id: str = Field(alias="TransitGatewayPolicyTableId")
    """The ID of the transit gateway policy table to associate with the transit gateway attachment."""

    transit_gateway_attachment_id: str = Field(alias="TransitGatewayAttachmentId")
    """The ID of the transit gateway attachment to associate with the policy table."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionAssociateTransitGatewayPolicyTableRequestDict(TypedDict):
    action: Literal["AssociateTransitGatewayPolicyTable"]
    version: Literal["2016-11-15"]
    transit_gateway_policy_table_id: str
    transit_gateway_attachment_id: str
    dry_run: NotRequired[bool]
