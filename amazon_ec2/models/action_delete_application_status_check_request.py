from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteApplicationStatusCheckRequest(SdkBaseModel):
    action: Literal["DeleteApplicationStatusCheck"] = Field(default="DeleteApplicationStatusCheck", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    application_status_check_id: str = Field(alias="ApplicationStatusCheckId")
    """The ID of the application status check to delete."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one
    time. If you retry a request with the same token, the service ignores the request but does not return an error. For
    more information, see Ensuring idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteApplicationStatusCheckRequestDict(TypedDict):
    action: Literal["DeleteApplicationStatusCheck"]
    version: Literal["2016-11-15"]
    application_status_check_id: str
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
