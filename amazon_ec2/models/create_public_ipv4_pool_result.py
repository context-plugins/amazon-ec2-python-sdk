from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreatePublicIpv4PoolResult(SdkBaseModel):
    pool_id: Optional[str] = Field(default=UNSET, alias="PoolId")
    """The ID of the public IPv4 pool."""


class CreatePublicIpv4PoolResultDict(TypedDict):
    pool_id: NotRequired[str]
