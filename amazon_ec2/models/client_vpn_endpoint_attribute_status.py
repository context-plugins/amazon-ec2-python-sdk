from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code import CodeOrStr


class ClientVpnEndpointAttributeStatus(SdkBaseModel):
    code: Optional[CodeOrStr] = Field(default=UNSET, alias="Code")
    """The status code."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The status message."""


class ClientVpnEndpointAttributeStatusDict(TypedDict):
    code: NotRequired[CodeOrStr]
    message: NotRequired[str]
