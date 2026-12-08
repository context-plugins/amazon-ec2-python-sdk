from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateTransitGatewayConnectRequestOptions(SdkBaseModel):
    protocol: Literal["gre"] = Field(default="gre", alias="Protocol")
    """The tunnel protocol."""


class CreateTransitGatewayConnectRequestOptionsDict(TypedDict):
    protocol: Literal["gre"]
