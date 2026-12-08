from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .secondary_subnet import SecondarySubnet, SecondarySubnetDict


class DeleteSecondarySubnetResult(SdkBaseModel):
    secondary_subnet: Optional[SecondarySubnet] = Field(default=UNSET, alias="SecondarySubnet")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was
    provided in the request."""


class DeleteSecondarySubnetResultDict(TypedDict):
    secondary_subnet: NotRequired[SecondarySubnetDict]
    client_token: NotRequired[str]
