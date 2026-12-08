from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_statuses_response_type import ApplicationStatusesResponseType, ApplicationStatusesResponseTypeDict


class DescribeApplicationStatusResult(SdkBaseModel):
    application_statuses: Optional[ApplicationStatusesResponseType] = Field(default=UNSET, alias="ApplicationStatuses")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeApplicationStatusResultDict(TypedDict):
    application_statuses: NotRequired[ApplicationStatusesResponseTypeDict]
    next_token: NotRequired[str]
