from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionCancelBundleTaskRequest(SdkBaseModel):
    action: Literal["CancelBundleTask"] = Field(default="CancelBundleTask", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    bundle_id: str = Field(alias="BundleId")
    """The ID of the bundle task."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCancelBundleTaskRequestDict(TypedDict):
    action: Literal["CancelBundleTask"]
    version: Literal["2016-11-15"]
    bundle_id: str
    dry_run: NotRequired[bool]
