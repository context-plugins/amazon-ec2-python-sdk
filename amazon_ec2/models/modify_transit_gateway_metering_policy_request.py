from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyTransitGatewayMeteringPolicyRequest(SdkBaseModel):
    transit_gateway_metering_policy_id: str = Field(alias="TransitGatewayMeteringPolicyId")
    """The ID of the transit gateway metering policy to modify."""

    add_middlebox_attachment_ids: Optional[list[str]] = Field(default=UNSET, alias="AddMiddleboxAttachmentIds")
    """The IDs of middlebox attachments to add to the metering policy."""

    remove_middlebox_attachment_ids: Optional[list[str]] = Field(default=UNSET, alias="RemoveMiddleboxAttachmentIds")
    """The IDs of middlebox attachments to remove from the metering policy."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ModifyTransitGatewayMeteringPolicyRequestDict(TypedDict):
    transit_gateway_metering_policy_id: str
    add_middlebox_attachment_ids: NotRequired[list[str]]
    remove_middlebox_attachment_ids: NotRequired[list[str]]
    dry_run: NotRequired[bool]
