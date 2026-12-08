from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .modify_transit_gateway_vpc_attachment_request_options import (
    ModifyTransitGatewayVpcAttachmentRequestOptions,
    ModifyTransitGatewayVpcAttachmentRequestOptionsDict,
)


class ActionModifyTransitGatewayVpcAttachmentRequest(SdkBaseModel):
    action: Literal["ModifyTransitGatewayVpcAttachment"] = Field(
        default="ModifyTransitGatewayVpcAttachment", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_attachment_id: str = Field(alias="TransitGatewayAttachmentId")
    """The ID of the attachment."""

    add_subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="AddSubnetIds")
    """The IDs of one or more subnets to add. You can specify at most one subnet per Availability Zone."""

    remove_subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="RemoveSubnetIds")
    """The IDs of one or more subnets to remove."""

    options: Optional[ModifyTransitGatewayVpcAttachmentRequestOptions] = Field(default=UNSET, alias="Options")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionModifyTransitGatewayVpcAttachmentRequestDict(TypedDict):
    action: Literal["ModifyTransitGatewayVpcAttachment"]
    version: Literal["2016-11-15"]
    transit_gateway_attachment_id: str
    add_subnet_ids: NotRequired[list[str]]
    remove_subnet_ids: NotRequired[list[str]]
    options: NotRequired[ModifyTransitGatewayVpcAttachmentRequestOptionsDict]
    dry_run: NotRequired[bool]
