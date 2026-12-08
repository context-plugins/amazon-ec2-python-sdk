from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IkeVersionsRequestListValue(SdkBaseModel):
    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The IKE version."""


class IkeVersionsRequestListValueDict(TypedDict):
    value: NotRequired[str]
