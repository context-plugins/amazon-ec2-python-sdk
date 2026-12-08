from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SecureBlobAttributeValue(SdkBaseModel):
    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The attribute value."""


class SecureBlobAttributeValueDict(TypedDict):
    value: NotRequired[str]
