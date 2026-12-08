from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_policy_table_association import (
    TransitGatewayPolicyTableAssociation,
    TransitGatewayPolicyTableAssociationDict,
)


class GetTransitGatewayPolicyTableAssociationsResult(SdkBaseModel):
    associations: Optional[list[TransitGatewayPolicyTableAssociation]] = Field(default=UNSET, alias="Associations")
    """Returns details about the transit gateway policy table association."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class GetTransitGatewayPolicyTableAssociationsResultDict(TypedDict):
    associations: NotRequired[list[TransitGatewayPolicyTableAssociationDict]]
    next_token: NotRequired[str]
