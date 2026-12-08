from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisableImageDeregistrationProtectionResult(SdkBaseModel):
    return_: Optional[str] = Field(default=UNSET, alias="Return")
    """Returns true if the request succeeds; otherwise, it returns an error."""


class DisableImageDeregistrationProtectionResultDict(TypedDict):
    return_: NotRequired[str]
