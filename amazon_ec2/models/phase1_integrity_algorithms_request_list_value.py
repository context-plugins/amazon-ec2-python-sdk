from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Phase1IntegrityAlgorithmsRequestListValue(SdkBaseModel):
    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value for the integrity algorithm."""


class Phase1IntegrityAlgorithmsRequestListValueDict(TypedDict):
    value: NotRequired[str]
