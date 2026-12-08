from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReplaceVpnTunnelResult(SdkBaseModel):
    return_: Optional[bool] = Field(default=UNSET, alias="Return")
    """Confirmation of replace tunnel operation."""


class ReplaceVpnTunnelResultDict(TypedDict):
    return_: NotRequired[bool]
