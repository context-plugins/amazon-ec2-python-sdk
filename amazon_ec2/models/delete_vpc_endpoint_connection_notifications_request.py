from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteVpcEndpointConnectionNotificationsRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    connection_notification_ids: list[str] = Field(alias="ConnectionNotificationIds")
    """The IDs of the notifications."""


class DeleteVpcEndpointConnectionNotificationsRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    connection_notification_ids: list[str]
