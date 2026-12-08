from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AttributeBooleanValue(SdkBaseModel):
    value: Optional[bool] = Field(default=UNSET, alias="Value")
    """The attribute value. The valid values are true or false."""


class AttributeBooleanValueDict(TypedDict):
    value: NotRequired[bool]
