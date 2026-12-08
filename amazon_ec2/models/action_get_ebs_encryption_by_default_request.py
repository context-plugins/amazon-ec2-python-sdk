from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionGetEbsEncryptionByDefaultRequest(SdkBaseModel):
    action: Literal["GetEbsEncryptionByDefault"] = Field(default="GetEbsEncryptionByDefault", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionGetEbsEncryptionByDefaultRequestDict(TypedDict):
    action: Literal["GetEbsEncryptionByDefault"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
