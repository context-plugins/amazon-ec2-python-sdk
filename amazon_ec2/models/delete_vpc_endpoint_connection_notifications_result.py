from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .unsuccessful_item import UnsuccessfulItem, UnsuccessfulItemDict


class DeleteVpcEndpointConnectionNotificationsResult(SdkBaseModel):
    unsuccessful: Optional[list[UnsuccessfulItem]] = Field(default=UNSET, alias="Unsuccessful")
    """Information about the notifications that could not be deleted successfully."""


class DeleteVpcEndpointConnectionNotificationsResultDict(TypedDict):
    unsuccessful: NotRequired[list[UnsuccessfulItemDict]]
