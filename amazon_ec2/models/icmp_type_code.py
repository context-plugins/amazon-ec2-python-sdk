from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IcmpTypeCode(SdkBaseModel):
    code: Optional[int] = Field(default=UNSET, alias="Code")
    """The ICMP code. A value of -1 means all codes for the specified ICMP type."""

    type_: Optional[int] = Field(default=UNSET, alias="Type")
    """The ICMP type. A value of -1 means all types."""


class IcmpTypeCodeDict(TypedDict):
    code: NotRequired[int]
    type_: NotRequired[int]
