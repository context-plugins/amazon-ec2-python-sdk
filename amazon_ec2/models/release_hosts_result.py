from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .unsuccessful_item import UnsuccessfulItem, UnsuccessfulItemDict


class ReleaseHostsResult(SdkBaseModel):
    successful: Optional[list[str]] = Field(default=UNSET, alias="Successful")
    """The IDs of the Dedicated Hosts that were successfully released."""

    unsuccessful: Optional[list[UnsuccessfulItem]] = Field(default=UNSET, alias="Unsuccessful")
    """The IDs of the Dedicated Hosts that could not be released, including an error message."""


class ReleaseHostsResultDict(TypedDict):
    successful: NotRequired[list[str]]
    unsuccessful: NotRequired[list[UnsuccessfulItemDict]]
