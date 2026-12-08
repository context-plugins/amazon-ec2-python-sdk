from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .unsuccessful_item_error import UnsuccessfulItemError, UnsuccessfulItemErrorDict


class UnsuccessfulItem(SdkBaseModel):
    error: Optional[UnsuccessfulItemError] = Field(default=UNSET, alias="Error")
    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the resource."""


class UnsuccessfulItemDict(TypedDict):
    error: NotRequired[UnsuccessfulItemErrorDict]
    resource_id: NotRequired[str]
