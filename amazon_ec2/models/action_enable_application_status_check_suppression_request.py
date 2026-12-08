from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionEnableApplicationStatusCheckSuppressionRequest(SdkBaseModel):
    action: Literal["EnableApplicationStatusCheckSuppression"] = Field(
        default="EnableApplicationStatusCheckSuppression", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    instance_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceIds")
    """The IDs of the instances for which to suppress application status checks."""

    duration_seconds: Optional[int] = Field(default=UNSET, alias="DurationSeconds")
    """The duration, in seconds, for which to suppress application status checks. If omitted, the application status
    check is suppressed indefinitely until you call DisableApplicationStatusCheckSuppression."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one
    time. If you retry a request with the same token, the service ignores the request but does not return an error. For
    more information, see Ensuring idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionEnableApplicationStatusCheckSuppressionRequestDict(TypedDict):
    action: Literal["EnableApplicationStatusCheckSuppression"]
    version: Literal["2016-11-15"]
    instance_ids: NotRequired[list[str]]
    duration_seconds: NotRequired[int]
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
