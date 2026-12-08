from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_secondary_network_api import (
    StateAmazonElasticComputeCloudSecondaryNetworkApiOrStr,
)
from .enums.type_amazon_elastic_compute_cloud_secondary_network_api import (
    TypeAmazonElasticComputeCloudSecondaryNetworkApiOrStr,
)
from .secondary_network_ipv4_cidr_block_association import (
    SecondaryNetworkIpv4CidrBlockAssociation,
    SecondaryNetworkIpv4CidrBlockAssociationDict,
)
from .tag_model import TagModel, TagModelDict


class SecondaryNetwork(SdkBaseModel):
    secondary_network_id: Optional[str] = Field(default=UNSET, alias="SecondaryNetworkId")
    """The ID of the secondary network."""

    secondary_network_arn: Optional[str] = Field(default=UNSET, alias="SecondaryNetworkArn")
    """The Amazon Resource Name (ARN) of the secondary network."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the secondary network."""

    type_: Optional[TypeAmazonElasticComputeCloudSecondaryNetworkApiOrStr] = Field(default=UNSET, alias="Type")
    """The type of the secondary network."""

    state: Optional[StateAmazonElasticComputeCloudSecondaryNetworkApiOrStr] = Field(default=UNSET, alias="State")
    """The state of the secondary network."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """The reason for the current state of the secondary network."""

    ipv4_cidr_block_associations: Optional[list[SecondaryNetworkIpv4CidrBlockAssociation]] = Field(
        default=UNSET, alias="Ipv4CidrBlockAssociations"
    )
    """Information about the IPv4 CIDR blocks associated with the secondary network."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the secondary network."""


class SecondaryNetworkDict(TypedDict):
    secondary_network_id: NotRequired[str]
    secondary_network_arn: NotRequired[str]
    owner_id: NotRequired[str]
    type_: NotRequired[TypeAmazonElasticComputeCloudSecondaryNetworkApiOrStr]
    state: NotRequired[StateAmazonElasticComputeCloudSecondaryNetworkApiOrStr]
    state_reason: NotRequired[str]
    ipv4_cidr_block_associations: NotRequired[list[SecondaryNetworkIpv4CidrBlockAssociationDict]]
    tags: NotRequired[list[TagModelDict]]
