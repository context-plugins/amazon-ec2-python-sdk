from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .unsuccessful_item import UnsuccessfulItem, UnsuccessfulItemDict


class CreateFlowLogsResult(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""

    flow_log_ids: Optional[list[str]] = Field(default=UNSET, alias="FlowLogIds")
    """The IDs of the flow logs."""

    unsuccessful: Optional[list[UnsuccessfulItem]] = Field(default=UNSET, alias="Unsuccessful")
    """Information about the flow logs that could not be created successfully."""


class CreateFlowLogsResultDict(TypedDict):
    client_token: NotRequired[str]
    flow_log_ids: NotRequired[list[str]]
    unsuccessful: NotRequired[list[UnsuccessfulItemDict]]
