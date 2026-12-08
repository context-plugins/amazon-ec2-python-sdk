from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .unsuccessful_item import UnsuccessfulItem, UnsuccessfulItemDict


class ModifyHostsResult(SdkBaseModel):
    successful: Optional[list[str]] = Field(default=UNSET, alias="Successful")
    """The IDs of the Dedicated Hosts that were successfully modified."""

    unsuccessful: Optional[list[UnsuccessfulItem]] = Field(default=UNSET, alias="Unsuccessful")
    """The IDs of the Dedicated Hosts that could not be modified. Check whether the setting you requested can be
    used."""


class ModifyHostsResultDict(TypedDict):
    successful: NotRequired[list[str]]
    unsuccessful: NotRequired[list[UnsuccessfulItemDict]]
