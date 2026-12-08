from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SpotInstanceStateFault(SdkBaseModel):
    code: Optional[str] = Field(default=UNSET, alias="Code")
    """The reason code for the Spot Instance state change."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The message for the Spot Instance state change."""


class SpotInstanceStateFaultDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
