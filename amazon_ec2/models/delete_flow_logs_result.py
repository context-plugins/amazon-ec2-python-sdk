from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .unsuccessful_item import UnsuccessfulItem, UnsuccessfulItemDict


class DeleteFlowLogsResult(SdkBaseModel):
    unsuccessful: Optional[list[UnsuccessfulItem]] = Field(default=UNSET, alias="Unsuccessful")
    """Information about the flow logs that could not be deleted successfully."""


class DeleteFlowLogsResultDict(TypedDict):
    unsuccessful: NotRequired[list[UnsuccessfulItemDict]]
