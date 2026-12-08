from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_cidr_block_state import VpcCidrBlockState, VpcCidrBlockStateDict


class VpcCidrBlockAssociation(SdkBaseModel):
    association_id: Optional[str] = Field(default=UNSET, alias="AssociationId")
    """The association ID for the IPv4 CIDR block."""

    cidr_block: Optional[str] = Field(default=UNSET, alias="CidrBlock")
    """The IPv4 CIDR block."""

    cidr_block_state: Optional[VpcCidrBlockState] = Field(default=UNSET, alias="CidrBlockState")


class VpcCidrBlockAssociationDict(TypedDict):
    association_id: NotRequired[str]
    cidr_block: NotRequired[str]
    cidr_block_state: NotRequired[VpcCidrBlockStateDict]
