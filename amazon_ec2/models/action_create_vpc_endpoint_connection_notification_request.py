from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionCreateVpcEndpointConnectionNotificationRequest(SdkBaseModel):
    action: Literal["CreateVpcEndpointConnectionNotification"] = Field(
        default="CreateVpcEndpointConnectionNotification", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    service_id: Optional[str] = Field(default=UNSET, alias="ServiceId")
    """The ID of the endpoint service."""

    vpc_endpoint_id: Optional[str] = Field(default=UNSET, alias="VpcEndpointId")
    """The ID of the endpoint."""

    connection_notification_arn: str = Field(alias="ConnectionNotificationArn")
    """The ARN of the SNS topic for the notifications."""

    connection_events: list[str] = Field(alias="ConnectionEvents")
    """The endpoint events for which to receive notifications. Valid values are Accept, Connect, Delete, and Reject."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see How to ensure idempotency."""


class ActionCreateVpcEndpointConnectionNotificationRequestDict(TypedDict):
    action: Literal["CreateVpcEndpointConnectionNotification"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    service_id: NotRequired[str]
    vpc_endpoint_id: NotRequired[str]
    connection_notification_arn: str
    connection_events: list[str]
    client_token: NotRequired[str]
