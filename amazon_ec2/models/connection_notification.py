from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.connection_notification_state import ConnectionNotificationStateOrStr
from .enums.connection_notification_type import ConnectionNotificationTypeOrStr


class ConnectionNotification(SdkBaseModel):
    connection_notification_id: Optional[str] = Field(default=UNSET, alias="ConnectionNotificationId")
    """The ID of the notification."""

    service_id: Optional[str] = Field(default=UNSET, alias="ServiceId")
    """The ID of the endpoint service."""

    vpc_endpoint_id: Optional[str] = Field(default=UNSET, alias="VpcEndpointId")
    """The ID of the VPC endpoint."""

    connection_notification_type: Optional[ConnectionNotificationTypeOrStr] = Field(
        default=UNSET, alias="ConnectionNotificationType"
    )
    """The type of notification."""

    connection_notification_arn: Optional[str] = Field(default=UNSET, alias="ConnectionNotificationArn")
    """The ARN of the SNS topic for the notification."""

    connection_events: Optional[list[str]] = Field(default=UNSET, alias="ConnectionEvents")
    """The events for the notification. Valid values are Accept, Connect, Delete, and Reject."""

    connection_notification_state: Optional[ConnectionNotificationStateOrStr] = Field(
        default=UNSET, alias="ConnectionNotificationState"
    )
    """The state of the notification."""

    service_region: Optional[str] = Field(default=UNSET, alias="ServiceRegion")
    """The Region for the endpoint service."""


class ConnectionNotificationDict(TypedDict):
    connection_notification_id: NotRequired[str]
    service_id: NotRequired[str]
    vpc_endpoint_id: NotRequired[str]
    connection_notification_type: NotRequired[ConnectionNotificationTypeOrStr]
    connection_notification_arn: NotRequired[str]
    connection_events: NotRequired[list[str]]
    connection_notification_state: NotRequired[ConnectionNotificationStateOrStr]
    service_region: NotRequired[str]
