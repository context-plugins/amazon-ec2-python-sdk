from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateTransitGatewayMeteringPolicyRequest(SdkBaseModel):
    action: Literal["CreateTransitGatewayMeteringPolicy"] = Field(
        default="CreateTransitGatewayMeteringPolicy", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_id: str = Field(alias="TransitGatewayId")
    """The ID of the transit gateway for which to create the metering policy."""

    middlebox_attachment_ids: Optional[list[str]] = Field(default=UNSET, alias="MiddleboxAttachmentIds")
    """The IDs of the middlebox attachments to include in the metering policy."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to assign to the metering policy."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateTransitGatewayMeteringPolicyRequestDict(TypedDict):
    action: Literal["CreateTransitGatewayMeteringPolicy"]
    version: Literal["2016-11-15"]
    transit_gateway_id: str
    middlebox_attachment_ids: NotRequired[list[str]]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
