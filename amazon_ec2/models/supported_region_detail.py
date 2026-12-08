from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SupportedRegionDetail(SdkBaseModel):
    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The Region code."""

    service_state: Optional[str] = Field(default=UNSET, alias="ServiceState")
    """The service state. The possible values are Pending, Available, Deleting, Deleted, Failed, and Closed."""


class SupportedRegionDetailDict(TypedDict):
    region: NotRequired[str]
    service_state: NotRequired[str]
