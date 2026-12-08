from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisassociateTransitGatewayPolicyTableRequest(SdkBaseModel):
    transit_gateway_policy_table_id: str = Field(alias="TransitGatewayPolicyTableId")
    """The ID of the disassociated policy table."""

    transit_gateway_attachment_id: str = Field(alias="TransitGatewayAttachmentId")
    """The ID of the transit gateway attachment to disassociate from the policy table."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DisassociateTransitGatewayPolicyTableRequestDict(TypedDict):
    transit_gateway_policy_table_id: str
    transit_gateway_attachment_id: str
    dry_run: NotRequired[bool]
