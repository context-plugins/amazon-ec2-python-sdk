from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteNatGatewayResult(SdkBaseModel):
    nat_gateway_id: Optional[str] = Field(default=UNSET, alias="NatGatewayId")
    """The ID of the NAT gateway."""


class DeleteNatGatewayResultDict(TypedDict):
    nat_gateway_id: NotRequired[str]
