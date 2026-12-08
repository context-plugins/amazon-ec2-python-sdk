from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Phase2IntegrityAlgorithmsRequestListValue(SdkBaseModel):
    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The integrity algorithm."""


class Phase2IntegrityAlgorithmsRequestListValueDict(TypedDict):
    value: NotRequired[str]
