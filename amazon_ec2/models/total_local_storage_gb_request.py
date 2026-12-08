from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TotalLocalStorageGbRequest(SdkBaseModel):
    min: Optional[float] = Field(default=UNSET, alias="Min")
    """The minimum amount of total local storage, in GB. To specify no minimum limit, omit this parameter."""

    max: Optional[float] = Field(default=UNSET, alias="Max")
    """The maximum amount of total local storage, in GB. To specify no maximum limit, omit this parameter."""


class TotalLocalStorageGbRequestDict(TypedDict):
    min: NotRequired[float]
    max: NotRequired[float]
