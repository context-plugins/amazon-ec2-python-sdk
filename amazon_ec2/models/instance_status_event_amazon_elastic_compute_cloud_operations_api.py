from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.code_instance_status_event import CodeInstanceStatusEventOrStr


class InstanceStatusEventAmazonElasticComputeCloudOperationsApi(SdkBaseModel):
    instance_event_id: Optional[str] = Field(default=UNSET, alias="InstanceEventId")
    """The ID of the event."""

    code: Optional[CodeInstanceStatusEventOrStr] = Field(default=UNSET, alias="Code")
    """The event code."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the event. After a scheduled event is completed, it can still be described for up to a week. If
    the event has been completed, this description starts with the following text: [Completed]."""

    not_after: Optional[RFC3339DateTime] = Field(default=UNSET, alias="NotAfter")
    """The latest scheduled end time for the event."""

    not_before: Optional[RFC3339DateTime] = Field(default=UNSET, alias="NotBefore")
    """The earliest scheduled start time for the event."""

    not_before_deadline: Optional[RFC3339DateTime] = Field(default=UNSET, alias="NotBeforeDeadline")
    """The deadline for starting the event."""


class InstanceStatusEventAmazonElasticComputeCloudOperationsApiDict(TypedDict):
    instance_event_id: NotRequired[str]
    code: NotRequired[CodeInstanceStatusEventOrStr]
    description: NotRequired[str]
    not_after: NotRequired[RFC3339DateTime]
    not_before: NotRequired[RFC3339DateTime]
    not_before_deadline: NotRequired[RFC3339DateTime]
