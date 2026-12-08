from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisableApplicationStatusCheckSuppressionRequest(SdkBaseModel):
    instance_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceIds")
    """The IDs of the instances for which to disable application status check suppression."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one
    time. If you retry a request with the same token, the service ignores the request but does not return an error. For
    more information, see Ensuring idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DisableApplicationStatusCheckSuppressionRequestDict(TypedDict):
    instance_ids: NotRequired[list[str]]
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
