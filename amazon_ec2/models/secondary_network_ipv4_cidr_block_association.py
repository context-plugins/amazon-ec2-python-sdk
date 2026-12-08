from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_secondary_network_ipv4_cidr_block_association import (
    StateSecondaryNetworkIpv4CidrBlockAssociationOrStr,
)


class SecondaryNetworkIpv4CidrBlockAssociation(SdkBaseModel):
    association_id: Optional[str] = Field(default=UNSET, alias="AssociationId")
    """The association ID for the IPv4 CIDR block."""

    cidr_block: Optional[str] = Field(default=UNSET, alias="CidrBlock")
    """The IPv4 CIDR block."""

    state: Optional[StateSecondaryNetworkIpv4CidrBlockAssociationOrStr] = Field(default=UNSET, alias="State")
    """The state of the CIDR block association."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """The reason for the current state of the CIDR block association."""


class SecondaryNetworkIpv4CidrBlockAssociationDict(TypedDict):
    association_id: NotRequired[str]
    cidr_block: NotRequired[str]
    state: NotRequired[StateSecondaryNetworkIpv4CidrBlockAssociationOrStr]
    state_reason: NotRequired[str]
