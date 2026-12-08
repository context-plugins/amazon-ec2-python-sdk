from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SendDiagnosticInterruptRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class SendDiagnosticInterruptRequestDict(TypedDict):
    instance_id: str
    dry_run: NotRequired[bool]
