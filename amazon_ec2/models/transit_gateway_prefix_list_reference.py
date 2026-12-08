from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_transit_gateway_prefix_list_reference_api import (
    StateAmazonElasticComputeCloudTransitGatewayPrefixListReferenceApiOrStr,
)
from .transit_gateway_prefix_list_attachment import (
    TransitGatewayPrefixListAttachment,
    TransitGatewayPrefixListAttachmentDict,
)


class TransitGatewayPrefixListReference(SdkBaseModel):
    transit_gateway_route_table_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayRouteTableId")
    """The ID of the transit gateway route table."""

    prefix_list_id: Optional[str] = Field(default=UNSET, alias="PrefixListId")
    """The ID of the prefix list."""

    prefix_list_owner_id: Optional[str] = Field(default=UNSET, alias="PrefixListOwnerId")
    """The ID of the prefix list owner."""

    state: Optional[StateAmazonElasticComputeCloudTransitGatewayPrefixListReferenceApiOrStr] = Field(
        default=UNSET, alias="State"
    )
    """The state of the prefix list reference."""

    blackhole: Optional[bool] = Field(default=UNSET, alias="Blackhole")
    """Indicates whether traffic that matches this route is dropped."""

    transit_gateway_attachment: Optional[TransitGatewayPrefixListAttachment] = Field(
        default=UNSET, alias="TransitGatewayAttachment"
    )


class TransitGatewayPrefixListReferenceDict(TypedDict):
    transit_gateway_route_table_id: NotRequired[str]
    prefix_list_id: NotRequired[str]
    prefix_list_owner_id: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudTransitGatewayPrefixListReferenceApiOrStr]
    blackhole: NotRequired[bool]
    transit_gateway_attachment: NotRequired[TransitGatewayPrefixListAttachmentDict]
