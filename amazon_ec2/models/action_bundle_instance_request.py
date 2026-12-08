from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .storage import Storage, StorageDict


class ActionBundleInstanceRequest(SdkBaseModel):
    action: Literal["BundleInstance"] = Field(default="BundleInstance", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance to bundle. Default: None"""

    storage: Storage = Field(alias="Storage")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionBundleInstanceRequestDict(TypedDict):
    action: Literal["BundleInstance"]
    version: Literal["2016-11-15"]
    instance_id: str
    storage: StorageDict
    dry_run: NotRequired[bool]
