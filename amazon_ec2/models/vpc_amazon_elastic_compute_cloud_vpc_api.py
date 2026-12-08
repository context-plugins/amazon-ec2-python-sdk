from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .block_public_access_states import BlockPublicAccessStates, BlockPublicAccessStatesDict
from .enums.instance_tenancy_vpc import InstanceTenancyVpcOrStr
from .enums.state_vpc import StateVpcOrStr
from .tag_model import TagModel, TagModelDict
from .vpc_cidr_block_association import VpcCidrBlockAssociation, VpcCidrBlockAssociationDict
from .vpc_encryption_control import VpcEncryptionControl, VpcEncryptionControlDict
from .vpc_ipv6_cidr_block_association import VpcIpv6CidrBlockAssociation, VpcIpv6CidrBlockAssociationDict


class VpcAmazonElasticComputeCloudVpcApi(SdkBaseModel):
    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the VPC."""

    instance_tenancy: Optional[InstanceTenancyVpcOrStr] = Field(default=UNSET, alias="InstanceTenancy")
    """The allowed tenancy of instances launched into the VPC."""

    ipv6_cidr_block_association_set: Optional[list[VpcIpv6CidrBlockAssociation]] = Field(
        default=UNSET, alias="Ipv6CidrBlockAssociationSet"
    )
    """Information about the IPv6 CIDR blocks associated with the VPC."""

    cidr_block_association_set: Optional[list[VpcCidrBlockAssociation]] = Field(
        default=UNSET, alias="CidrBlockAssociationSet"
    )
    """Information about the IPv4 CIDR blocks associated with the VPC."""

    is_default: Optional[bool] = Field(default=UNSET, alias="IsDefault")
    """Indicates whether the VPC is the default VPC."""

    encryption_control: Optional[VpcEncryptionControl] = Field(default=UNSET, alias="EncryptionControl")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the VPC."""

    block_public_access_states: Optional[BlockPublicAccessStates] = Field(
        default=UNSET, alias="BlockPublicAccessStates"
    )
    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC."""

    state: Optional[StateVpcOrStr] = Field(default=UNSET, alias="State")
    """The current state of the VPC."""

    cidr_block: Optional[str] = Field(default=UNSET, alias="CidrBlock")
    """The primary IPv4 CIDR block for the VPC."""

    dhcp_options_id: Optional[str] = Field(default=UNSET, alias="DhcpOptionsId")
    """The ID of the set of DHCP options you've associated with the VPC."""


class VpcAmazonElasticComputeCloudVpcApiDict(TypedDict):
    owner_id: NotRequired[str]
    instance_tenancy: NotRequired[InstanceTenancyVpcOrStr]
    ipv6_cidr_block_association_set: NotRequired[list[VpcIpv6CidrBlockAssociationDict]]
    cidr_block_association_set: NotRequired[list[VpcCidrBlockAssociationDict]]
    is_default: NotRequired[bool]
    encryption_control: NotRequired[VpcEncryptionControlDict]
    tags: NotRequired[list[TagModelDict]]
    block_public_access_states: NotRequired[BlockPublicAccessStatesDict]
    vpc_id: NotRequired[str]
    state: NotRequired[StateVpcOrStr]
    cidr_block: NotRequired[str]
    dhcp_options_id: NotRequired[str]
