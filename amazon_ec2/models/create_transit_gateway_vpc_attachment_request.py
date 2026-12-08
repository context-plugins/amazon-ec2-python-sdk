from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_transit_gateway_vpc_attachment_request_options import (
    CreateTransitGatewayVpcAttachmentRequestOptions,
    CreateTransitGatewayVpcAttachmentRequestOptionsDict,
)
from .tag_specification import TagSpecification, TagSpecificationDict


class CreateTransitGatewayVpcAttachmentRequest(SdkBaseModel):
    transit_gateway_id: str = Field(alias="TransitGatewayId")
    """The ID of the transit gateway."""

    vpc_id: str = Field(alias="VpcId")
    """The ID of the VPC."""

    subnet_ids: list[str] = Field(alias="SubnetIds")
    """The IDs of one or more subnets. You can specify only one subnet per Availability Zone. You must specify at least
    one subnet, but we recommend that you specify two subnets for better availability. The transit gateway uses one IP
    address from each specified subnet."""

    options: Optional[CreateTransitGatewayVpcAttachmentRequestOptions] = Field(default=UNSET, alias="Options")
    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the VPC attachment."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class CreateTransitGatewayVpcAttachmentRequestDict(TypedDict):
    transit_gateway_id: str
    vpc_id: str
    subnet_ids: list[str]
    options: NotRequired[CreateTransitGatewayVpcAttachmentRequestOptionsDict]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
