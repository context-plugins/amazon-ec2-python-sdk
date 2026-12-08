from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subnet_ipv6_cidr_block_association import SubnetIpv6CidrBlockAssociation, SubnetIpv6CidrBlockAssociationDict


class DisassociateSubnetCidrBlockResult(SdkBaseModel):
    ipv6_cidr_block_association: Optional[SubnetIpv6CidrBlockAssociation] = Field(
        default=UNSET, alias="Ipv6CidrBlockAssociation"
    )
    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet."""


class DisassociateSubnetCidrBlockResultDict(TypedDict):
    ipv6_cidr_block_association: NotRequired[SubnetIpv6CidrBlockAssociationDict]
    subnet_id: NotRequired[str]
