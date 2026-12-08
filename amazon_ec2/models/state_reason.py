from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StateReason(SdkBaseModel):
    code: Optional[str] = Field(default=UNSET, alias="Code")
    """The reason code for the state change."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The message for the state change. Server.InsufficientInstanceCapacity: There was insufficient capacity available
    to satisfy the launch request. Server.InternalError: An internal error caused the instance to terminate during
    launch. Server.ScheduledStop: The instance was stopped due to a scheduled retirement. Server.SpotInstanceShutdown:
    The instance was stopped because the number of Spot requests with a maximum price equal to or higher than the Spot
    price exceeded available capacity or because of an increase in the Spot price. Server.SpotInstanceTermination: The
    instance was terminated because"""


class StateReasonDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
