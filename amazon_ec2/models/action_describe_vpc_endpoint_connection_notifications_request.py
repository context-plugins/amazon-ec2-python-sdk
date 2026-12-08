from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeVpcEndpointConnectionNotificationsRequest(SdkBaseModel):
    action: Literal["DescribeVpcEndpointConnectionNotifications"] = Field(
        default="DescribeVpcEndpointConnectionNotifications", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    connection_notification_id: Optional[str] = Field(default=UNSET, alias="ConnectionNotificationId")
    """The ID of the notification."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. connection-notification-arn - The ARN of the SNS topic for the notification.
    connection-notification-id - The ID of the notification. connection-notification-state - The state of the
    notification (Enabled | Disabled). connection-notification-type - The type of notification (Topic). service-id - The
    ID of the endpoint service. vpc-endpoint-id - The ID of the VPC endpoint."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in a single call. To retrieve the remaining results, make another request
    with the returned NextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to request the next page of results."""


class ActionDescribeVpcEndpointConnectionNotificationsRequestDict(TypedDict):
    action: Literal["DescribeVpcEndpointConnectionNotifications"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    connection_notification_id: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
