from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SerialConsoleSessionUnavailableException(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")


class SerialConsoleSessionUnavailableExceptionDict(TypedDict):
    message: NotRequired[str]
