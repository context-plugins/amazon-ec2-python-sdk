from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_transit_gateway_vpc_attachment_api import (
    StateAmazonElasticComputeCloudTransitGatewayVpcAttachmentApiOrStr,
)
from .tag_model import TagModel, TagModelDict
from .transit_gateway_vpc_attachment_options import (
    TransitGatewayVpcAttachmentOptions,
    TransitGatewayVpcAttachmentOptionsDict,
)


class TransitGatewayVpcAttachment(SdkBaseModel):
    transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentId")
    """The ID of the attachment."""

    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of the transit gateway."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC."""

    vpc_owner_id: Optional[str] = Field(default=UNSET, alias="VpcOwnerId")
    """The ID of the Amazon Web Services account that owns the VPC."""

    state: Optional[StateAmazonElasticComputeCloudTransitGatewayVpcAttachmentApiOrStr] = Field(
        default=UNSET, alias="State"
    )
    """The state of the VPC attachment. Note that the initiating state has been deprecated."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """The IDs of the subnets."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The creation time."""

    options: Optional[TransitGatewayVpcAttachmentOptions] = Field(default=UNSET, alias="Options")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the VPC attachment."""


class TransitGatewayVpcAttachmentDict(TypedDict):
    transit_gateway_attachment_id: NotRequired[str]
    transit_gateway_id: NotRequired[str]
    vpc_id: NotRequired[str]
    vpc_owner_id: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudTransitGatewayVpcAttachmentApiOrStr]
    subnet_ids: NotRequired[list[str]]
    creation_time: NotRequired[RFC3339DateTime]
    options: NotRequired[TransitGatewayVpcAttachmentOptionsDict]
    tags: NotRequired[list[TagModelDict]]
