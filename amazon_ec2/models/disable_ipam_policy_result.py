from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisableIpamPolicyResult(SdkBaseModel):
    return_: Optional[bool] = Field(default=UNSET, alias="Return")
    """Returns true if the IPAM policy was successfully disabled."""


class DisableIpamPolicyResultDict(TypedDict):
    return_: NotRequired[bool]
