from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_notification import ConnectionNotification, ConnectionNotificationDict


class DescribeVpcEndpointConnectionNotificationsResult(SdkBaseModel):
    connection_notification_set: Optional[list[ConnectionNotification]] = Field(
        default=UNSET, alias="ConnectionNotificationSet"
    )
    """The notifications."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeVpcEndpointConnectionNotificationsResultDict(TypedDict):
    connection_notification_set: NotRequired[list[ConnectionNotificationDict]]
    next_token: NotRequired[str]
