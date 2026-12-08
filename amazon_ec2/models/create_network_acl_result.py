from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_acl import NetworkAcl, NetworkAclDict


class CreateNetworkAclResult(SdkBaseModel):
    network_acl: Optional[NetworkAcl] = Field(default=UNSET, alias="NetworkAcl")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was
    provided in the request."""


class CreateNetworkAclResultDict(TypedDict):
    network_acl: NotRequired[NetworkAclDict]
    client_token: NotRequired[str]
