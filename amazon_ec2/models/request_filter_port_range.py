from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RequestFilterPortRange(SdkBaseModel):
    from_port: Optional[int] = Field(default=UNSET, alias="FromPort")
    """The first port in the range."""

    to_port: Optional[int] = Field(default=UNSET, alias="ToPort")
    """The last port in the range."""


class RequestFilterPortRangeDict(TypedDict):
    from_port: NotRequired[int]
    to_port: NotRequired[int]
