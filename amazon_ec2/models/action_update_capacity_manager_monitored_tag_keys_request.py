from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionUpdateCapacityManagerMonitoredTagKeysRequest(SdkBaseModel):
    action: Literal["UpdateCapacityManagerMonitoredTagKeys"] = Field(
        default="UpdateCapacityManagerMonitoredTagKeys", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    activate_tag_keys: Optional[list[str]] = Field(default=UNSET, alias="ActivateTagKeys")
    """The tag keys to activate for monitoring. Once activated, these tag keys will be included as dimensions in
    capacity metric data."""

    deactivate_tag_keys: Optional[list[str]] = Field(default=UNSET, alias="DeactivateTagKeys")
    """The tag keys to deactivate. Deactivated tag keys will no longer be included as dimensions in capacity metric
    data."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""


class ActionUpdateCapacityManagerMonitoredTagKeysRequestDict(TypedDict):
    action: Literal["UpdateCapacityManagerMonitoredTagKeys"]
    version: Literal["2016-11-15"]
    activate_tag_keys: NotRequired[list[str]]
    deactivate_tag_keys: NotRequired[list[str]]
    dry_run: NotRequired[bool]
    client_token: NotRequired[str]
