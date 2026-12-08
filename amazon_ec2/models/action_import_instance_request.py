from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .disk_image import DiskImage, DiskImageDict
from .import_instance_launch_specification import (
    ImportInstanceLaunchSpecification,
    ImportInstanceLaunchSpecificationDict,
)


class ActionImportInstanceRequest(SdkBaseModel):
    action: Literal["ImportInstance"] = Field(default="ImportInstance", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the instance being imported."""

    launch_specification: Optional[ImportInstanceLaunchSpecification] = Field(
        default=UNSET, alias="LaunchSpecification"
    )
    disk_images: Optional[list[DiskImage]] = Field(default=UNSET, alias="DiskImages")
    """The disk image."""

    platform: Literal["Windows"] = Field(default="Windows", alias="Platform")
    """The instance operating system."""


class ActionImportInstanceRequestDict(TypedDict):
    action: Literal["ImportInstance"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    description: NotRequired[str]
    launch_specification: NotRequired[ImportInstanceLaunchSpecificationDict]
    disk_images: NotRequired[list[DiskImageDict]]
    platform: Literal["Windows"]
