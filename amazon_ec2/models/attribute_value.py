from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AttributeValue(SdkBaseModel):
    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The attribute value. The value is case-sensitive."""


class AttributeValueDict(TypedDict):
    value: NotRequired[str]
