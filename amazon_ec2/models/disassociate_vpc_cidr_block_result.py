from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_cidr_block_association import VpcCidrBlockAssociation, VpcCidrBlockAssociationDict
from .vpc_ipv6_cidr_block_association import VpcIpv6CidrBlockAssociation, VpcIpv6CidrBlockAssociationDict


class DisassociateVpcCidrBlockResult(SdkBaseModel):
    ipv6_cidr_block_association: Optional[VpcIpv6CidrBlockAssociation] = Field(
        default=UNSET, alias="Ipv6CidrBlockAssociation"
    )
    cidr_block_association: Optional[VpcCidrBlockAssociation] = Field(default=UNSET, alias="CidrBlockAssociation")
    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC."""


class DisassociateVpcCidrBlockResultDict(TypedDict):
    ipv6_cidr_block_association: NotRequired[VpcIpv6CidrBlockAssociationDict]
    cidr_block_association: NotRequired[VpcCidrBlockAssociationDict]
    vpc_id: NotRequired[str]
