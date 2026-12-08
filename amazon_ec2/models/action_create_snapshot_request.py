from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.location import LocationOrStr
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateSnapshotRequest(SdkBaseModel):
    action: Literal["CreateSnapshot"] = Field(default="CreateSnapshot", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the snapshot."""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """Only supported for volumes on Outposts. If the source volume is not on an Outpost, omit this parameter. To create
    the snapshot on the same Outpost as the source volume, specify the ARN of that Outpost. The snapshot must be created
    on the same Outpost as the volume. To create the snapshot in the parent Region of the Outpost, omit this parameter.
    For more information, see Create local snapshots from volumes on an Outpost in the Amazon EBS User Guide."""

    volume_id: str = Field(alias="VolumeId")
    """The ID of the Amazon EBS volume."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the snapshot during creation."""

    location: Optional[LocationOrStr] = Field(default=UNSET, alias="Location")
    """Only supported for volumes in Local Zones. If the source volume is not in a Local Zone, omit this parameter. To
    create a local snapshot in the same Local Zone as the source volume, specify local. To create a regional snapshot in
    the parent Region of the Local Zone, specify regional or omit this parameter. Default value: regional"""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateSnapshotRequestDict(TypedDict):
    action: Literal["CreateSnapshot"]
    version: Literal["2016-11-15"]
    description: NotRequired[str]
    outpost_arn: NotRequired[str]
    volume_id: str
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    location: NotRequired[LocationOrStr]
    dry_run: NotRequired[bool]
