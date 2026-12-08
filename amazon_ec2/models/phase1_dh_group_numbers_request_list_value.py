from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Phase1DhGroupNumbersRequestListValue(SdkBaseModel):
    value: Optional[int] = Field(default=UNSET, alias="Value")
    """The Diffie-Hellmann group number."""


class Phase1DhGroupNumbersRequestListValueDict(TypedDict):
    value: NotRequired[int]
