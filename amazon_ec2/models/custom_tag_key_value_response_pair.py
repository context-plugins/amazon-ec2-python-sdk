from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomTagKeyValueResponsePair(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The key of the tag."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value of the tag."""


class CustomTagKeyValueResponsePairDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
