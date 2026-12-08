from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AcceleratorCountRequest(SdkBaseModel):
    min: Optional[int] = Field(default=UNSET, alias="Min")
    """The minimum number of accelerators. To specify no minimum limit, omit this parameter."""

    max: Optional[int] = Field(default=UNSET, alias="Max")
    """The maximum number of accelerators. To specify no maximum limit, omit this parameter. To exclude
    accelerator-enabled instance types, set Max to 0."""


class AcceleratorCountRequestDict(TypedDict):
    min: NotRequired[int]
    max: NotRequired[int]
