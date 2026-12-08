from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AvailabilityZoneMessage(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The message about the Availability Zone, Local Zone, or Wavelength Zone."""


class AvailabilityZoneMessageDict(TypedDict):
    message: NotRequired[str]
