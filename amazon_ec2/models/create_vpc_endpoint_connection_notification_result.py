from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_notification import ConnectionNotification, ConnectionNotificationDict


class CreateVpcEndpointConnectionNotificationResult(SdkBaseModel):
    connection_notification: Optional[ConnectionNotification] = Field(default=UNSET, alias="ConnectionNotification")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""


class CreateVpcEndpointConnectionNotificationResultDict(TypedDict):
    connection_notification: NotRequired[ConnectionNotificationDict]
    client_token: NotRequired[str]
