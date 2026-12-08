from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateRestoreImageTaskRequest(SdkBaseModel):
    action: Literal["CreateRestoreImageTask"] = Field(default="CreateRestoreImageTask", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    bucket: str = Field(alias="Bucket")
    """The name of the Amazon S3 bucket that contains the stored AMI object."""

    object_key: str = Field(alias="ObjectKey")
    """The name of the stored AMI object in the bucket."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name for the restored AMI. The name must be unique for AMIs in the Region for this account. If you do not
    provide a name, the new AMI gets the same name as the original AMI."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the AMI and snapshots on restoration. You can tag the AMI, the snapshots, or both. To tag
    the AMI, the value for ResourceType must be image. To tag the snapshots, the value for ResourceType must be
    snapshot. The same tag is applied to all of the snapshots that are created."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateRestoreImageTaskRequestDict(TypedDict):
    action: Literal["CreateRestoreImageTask"]
    version: Literal["2016-11-15"]
    bucket: str
    object_key: str
    name: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
