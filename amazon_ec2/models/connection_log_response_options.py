from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectionLogResponseOptions(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Indicates whether client connection logging is enabled for the Client VPN endpoint."""

    cloudwatch_log_group: Optional[str] = Field(default=UNSET, alias="CloudwatchLogGroup")
    """The name of the Amazon CloudWatch Logs log group to which connection logging data is published."""

    cloudwatch_log_stream: Optional[str] = Field(default=UNSET, alias="CloudwatchLogStream")
    """The name of the Amazon CloudWatch Logs log stream to which connection logging data is published."""

    include_authorization_policy_context: Optional[bool] = Field(
        default=UNSET, alias="IncludeAuthorizationPolicyContext"
    )
    """Specifies whether the authorization policy evaluation context is included in the connection logs for the Client
    VPN endpoint."""


class ConnectionLogResponseOptionsDict(TypedDict):
    enabled: NotRequired[bool]
    cloudwatch_log_group: NotRequired[str]
    cloudwatch_log_stream: NotRequired[str]
    include_authorization_policy_context: NotRequired[bool]
