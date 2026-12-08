from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetTransitGatewayAttachmentNatConfigurationRequest(SdkBaseModel):
    transit_gateway_attachment_id: str = Field(alias="TransitGatewayAttachmentId")
    """The ID of the transit gateway attachment."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class GetTransitGatewayAttachmentNatConfigurationRequestDict(TypedDict):
    transit_gateway_attachment_id: str
    dry_run: NotRequired[bool]
