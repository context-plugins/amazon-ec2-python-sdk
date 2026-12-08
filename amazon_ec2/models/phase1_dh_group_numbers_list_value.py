from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Phase1DhGroupNumbersListValue(SdkBaseModel):
    value: Optional[int] = Field(default=UNSET, alias="Value")
    """The Diffie-Hellmann group number."""


class Phase1DhGroupNumbersListValueDict(TypedDict):
    value: NotRequired[int]
