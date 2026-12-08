from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionCreateSpotDatafeedSubscriptionRequest(SdkBaseModel):
    action: Literal["CreateSpotDatafeedSubscription"] = Field(default="CreateSpotDatafeedSubscription", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    bucket: str = Field(alias="Bucket")
    """The name of the Amazon S3 bucket in which to store the Spot Instance data feed. For more information about bucket
    names, see Bucket naming rules in the Amazon S3 User Guide."""

    prefix: Optional[str] = Field(default=UNSET, alias="Prefix")
    """The prefix for the data feed file names."""


class ActionCreateSpotDatafeedSubscriptionRequestDict(TypedDict):
    action: Literal["CreateSpotDatafeedSubscription"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    bucket: str
    prefix: NotRequired[str]
