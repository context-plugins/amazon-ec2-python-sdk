from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeletePublicIpv4PoolResult(SdkBaseModel):
    return_value: Optional[bool] = Field(default=UNSET, alias="ReturnValue")
    """Information about the result of deleting the public IPv4 pool."""


class DeletePublicIpv4PoolResultDict(TypedDict):
    return_value: NotRequired[bool]
