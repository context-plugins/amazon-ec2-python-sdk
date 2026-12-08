from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectionLogOptions(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Indicates whether connection logging is enabled."""

    cloudwatch_log_group: Optional[str] = Field(default=UNSET, alias="CloudwatchLogGroup")
    """The name of the CloudWatch Logs log group. Required if connection logging is enabled."""

    cloudwatch_log_stream: Optional[str] = Field(default=UNSET, alias="CloudwatchLogStream")
    """The name of the CloudWatch Logs log stream to which the connection data is published."""

    include_authorization_policy_context: Optional[bool] = Field(
        default=UNSET, alias="IncludeAuthorizationPolicyContext"
    )
    """Specifies whether to include the authorization policy evaluation context in the connection logs for the Client
    VPN endpoint."""


class ConnectionLogOptionsDict(TypedDict):
    enabled: NotRequired[bool]
    cloudwatch_log_group: NotRequired[str]
    cloudwatch_log_stream: NotRequired[str]
    include_authorization_policy_context: NotRequired[bool]
