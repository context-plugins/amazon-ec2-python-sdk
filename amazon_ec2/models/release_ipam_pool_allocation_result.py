from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReleaseIpamPoolAllocationResult(SdkBaseModel):
    success: Optional[bool] = Field(default=UNSET, alias="Success")
    """Indicates if the release was successful."""


class ReleaseIpamPoolAllocationResultDict(TypedDict):
    success: NotRequired[bool]
