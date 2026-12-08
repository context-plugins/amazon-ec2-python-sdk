from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PropagatingVgw(SdkBaseModel):
    gateway_id: Optional[str] = Field(default=UNSET, alias="GatewayId")
    """The ID of the virtual private gateway."""


class PropagatingVgwDict(TypedDict):
    gateway_id: NotRequired[str]
