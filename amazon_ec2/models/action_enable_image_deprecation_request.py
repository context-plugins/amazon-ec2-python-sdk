from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActionEnableImageDeprecationRequest(SdkBaseModel):
    action: Literal["EnableImageDeprecation"] = Field(default="EnableImageDeprecation", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    image_id: str = Field(alias="ImageId")
    """The ID of the AMI."""

    deprecate_at: RFC3339DateTime = Field(alias="DeprecateAt")
    """The date and time to deprecate the AMI, in UTC, in the following format: YYYY-MM-DDTHH:MM:SSZ. If you specify a
    value for seconds, Amazon EC2 rounds the seconds to the nearest minute. You can’t specify a date in the past. The
    upper limit for DeprecateAt is 10 years from now, except for public AMIs, where the upper limit is 2 years from the
    creation date."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionEnableImageDeprecationRequestDict(TypedDict):
    action: Literal["EnableImageDeprecation"]
    version: Literal["2016-11-15"]
    image_id: str
    deprecate_at: RFC3339DateTime
    dry_run: NotRequired[bool]
