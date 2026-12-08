from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TotalLocalStorageGb(SdkBaseModel):
    min: Optional[float] = Field(default=UNSET, alias="Min")
    """The minimum amount of total local storage, in GB. If this parameter is not specified, there is no minimum
    limit."""

    max: Optional[float] = Field(default=UNSET, alias="Max")
    """The maximum amount of total local storage, in GB. If this parameter is not specified, there is no maximum
    limit."""


class TotalLocalStorageGbDict(TypedDict):
    min: NotRequired[float]
    max: NotRequired[float]
