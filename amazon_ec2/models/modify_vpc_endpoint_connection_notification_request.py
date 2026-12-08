from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyVpcEndpointConnectionNotificationRequest(SdkBaseModel):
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


class ModifyVpcEndpointConnectionNotificationRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    connection_notification_id: str
    connection_notification_arn: NotRequired[str]
    connection_events: NotRequired[list[str]]
