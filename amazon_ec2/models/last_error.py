from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LastError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The error message for the VPC endpoint error."""

    code: Optional[str] = Field(default=UNSET, alias="Code")
    """The error code for the VPC endpoint error."""


class LastErrorDict(TypedDict):
    message: NotRequired[str]
    code: NotRequired[str]
