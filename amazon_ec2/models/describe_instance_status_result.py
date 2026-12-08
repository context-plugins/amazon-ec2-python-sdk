from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_status import InstanceStatus, InstanceStatusDict


class DescribeInstanceStatusResult(SdkBaseModel):
    instance_statuses: Optional[list[InstanceStatus]] = Field(default=UNSET, alias="InstanceStatuses")
    """Information about the status of the instances."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeInstanceStatusResultDict(TypedDict):
    instance_statuses: NotRequired[list[InstanceStatusDict]]
    next_token: NotRequired[str]
