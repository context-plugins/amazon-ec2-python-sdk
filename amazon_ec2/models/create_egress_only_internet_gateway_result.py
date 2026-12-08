from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .egress_only_internet_gateway import EgressOnlyInternetGateway, EgressOnlyInternetGatewayDict


class CreateEgressOnlyInternetGatewayResult(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""

    egress_only_internet_gateway: Optional[EgressOnlyInternetGateway] = Field(
        default=UNSET, alias="EgressOnlyInternetGateway"
    )


class CreateEgressOnlyInternetGatewayResultDict(TypedDict):
    client_token: NotRequired[str]
    egress_only_internet_gateway: NotRequired[EgressOnlyInternetGatewayDict]
