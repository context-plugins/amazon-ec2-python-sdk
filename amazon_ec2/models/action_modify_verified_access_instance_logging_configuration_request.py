from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .verified_access_log_options import VerifiedAccessLogOptions, VerifiedAccessLogOptionsDict


class ActionModifyVerifiedAccessInstanceLoggingConfigurationRequest(SdkBaseModel):
    action: Literal["ModifyVerifiedAccessInstanceLoggingConfiguration"] = Field(
        default="ModifyVerifiedAccessInstanceLoggingConfiguration", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    verified_access_instance_id: str = Field(alias="VerifiedAccessInstanceId")
    """The ID of the Verified Access instance."""

    access_logs: VerifiedAccessLogOptions = Field(alias="AccessLogs")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more
    information, see Ensuring idempotency."""


class ActionModifyVerifiedAccessInstanceLoggingConfigurationRequestDict(TypedDict):
    action: Literal["ModifyVerifiedAccessInstanceLoggingConfiguration"]
    version: Literal["2016-11-15"]
    verified_access_instance_id: str
    access_logs: VerifiedAccessLogOptionsDict
    dry_run: NotRequired[bool]
    client_token: NotRequired[str]
