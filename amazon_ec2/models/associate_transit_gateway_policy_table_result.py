from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_policy_table_association import (
    TransitGatewayPolicyTableAssociation,
    TransitGatewayPolicyTableAssociationDict,
)


class AssociateTransitGatewayPolicyTableResult(SdkBaseModel):
    association: Optional[TransitGatewayPolicyTableAssociation] = Field(default=UNSET, alias="Association")


class AssociateTransitGatewayPolicyTableResultDict(TypedDict):
    association: NotRequired[TransitGatewayPolicyTableAssociationDict]
