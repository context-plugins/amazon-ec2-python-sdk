from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteKeyPairRequest(SdkBaseModel):
    action: Literal["DeleteKeyPair"] = Field(default="DeleteKeyPair", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    key_name: Optional[str] = Field(default=UNSET, alias="KeyName")
    """The name of the key pair."""

    key_pair_id: Optional[str] = Field(default=UNSET, alias="KeyPairId")
    """The ID of the key pair."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteKeyPairRequestDict(TypedDict):
    action: Literal["DeleteKeyPair"]
    version: Literal["2016-11-15"]
    key_name: NotRequired[str]
    key_pair_id: NotRequired[str]
    dry_run: NotRequired[bool]
