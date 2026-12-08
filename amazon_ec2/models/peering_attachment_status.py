from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PeeringAttachmentStatus(SdkBaseModel):
    code: Optional[str] = Field(default=UNSET, alias="Code")
    """The status code."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The status message, if applicable."""


class PeeringAttachmentStatusDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
