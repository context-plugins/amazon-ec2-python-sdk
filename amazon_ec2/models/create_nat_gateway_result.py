from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .nat_gateway import NatGateway, NatGatewayDict


class CreateNatGatewayResult(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was
    provided in the request."""

    nat_gateway: Optional[NatGateway] = Field(default=UNSET, alias="NatGateway")


class CreateNatGatewayResultDict(TypedDict):
    client_token: NotRequired[str]
    nat_gateway: NotRequired[NatGatewayDict]
