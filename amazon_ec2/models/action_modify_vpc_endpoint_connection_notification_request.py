from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionModifyVpcEndpointConnectionNotificationRequest(SdkBaseModel):
    action: Literal["ModifyVpcEndpointConnectionNotification"] = Field(
        default="ModifyVpcEndpointConnectionNotification", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    connection_notification_id: str = Field(alias="ConnectionNotificationId")
    """The ID of the notification."""

    connection_notification_arn: Optional[str] = Field(default=UNSET, alias="ConnectionNotificationArn")
    """The ARN for the SNS topic for the notification."""

    connection_events: Optional[list[str]] = Field(default=UNSET, alias="ConnectionEvents")
    """The events for the endpoint. Valid values are Accept, Connect, Delete, and Reject."""


class ActionModifyVpcEndpointConnectionNotificationRequestDict(TypedDict):
    action: Literal["ModifyVpcEndpointConnectionNotification"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    connection_notification_id: str
    connection_notification_arn: NotRequired[str]
    connection_events: NotRequired[list[str]]
