from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccountAttributeValue(SdkBaseModel):
    attribute_value: Optional[str] = Field(default=UNSET, alias="AttributeValue")
    """The value of the attribute."""


class AccountAttributeValueDict(TypedDict):
    attribute_value: NotRequired[str]
