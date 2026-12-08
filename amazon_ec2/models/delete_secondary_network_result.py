from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .secondary_network import SecondaryNetwork, SecondaryNetworkDict


class DeleteSecondaryNetworkResult(SdkBaseModel):
    secondary_network: Optional[SecondaryNetwork] = Field(default=UNSET, alias="SecondaryNetwork")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was
    provided in the request."""


class DeleteSecondaryNetworkResultDict(TypedDict):
    secondary_network: NotRequired[SecondaryNetworkDict]
    client_token: NotRequired[str]
