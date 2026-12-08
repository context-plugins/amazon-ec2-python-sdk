from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_status_check_response_object import (
    ApplicationStatusCheckResponseObject,
    ApplicationStatusCheckResponseObjectDict,
)


class DescribeApplicationStatusChecksResult(SdkBaseModel):
    application_status_checks: Optional[list[ApplicationStatusCheckResponseObject]] = Field(
        default=UNSET, alias="ApplicationStatusChecks"
    )
    """Information about the application status checks."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeApplicationStatusChecksResultDict(TypedDict):
    application_status_checks: NotRequired[list[ApplicationStatusCheckResponseObjectDict]]
    next_token: NotRequired[str]
