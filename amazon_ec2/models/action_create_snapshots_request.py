from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.copy_tags_from_source import CopyTagsFromSourceOrStr
from .enums.location_variant_hpjwps import LocationVariantHpjwpsOrStr
from .instance_specification import InstanceSpecification, InstanceSpecificationDict
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateSnapshotsRequest(SdkBaseModel):
    action: Literal["CreateSnapshots"] = Field(default="CreateSnapshots", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description propagated to every snapshot specified by the instance."""

    instance_specification: InstanceSpecification = Field(alias="InstanceSpecification")
    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """Only supported for instances on Outposts. If the source instance is not on an Outpost, omit this parameter. To
    create the snapshots on the same Outpost as the source instance, specify the ARN of that Outpost. The snapshots must
    be created on the same Outpost as the instance. To create the snapshots in the parent Region of the Outpost, omit
    this parameter. For more information, see Create local snapshots from volumes on an Outpost in the Amazon EBS User
    Guide."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """Tags to apply to every snapshot specified by the instance."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    copy_tags_from_source: Optional[CopyTagsFromSourceOrStr] = Field(default=UNSET, alias="CopyTagsFromSource")
    """Copies the tags from the specified volume to corresponding snapshot."""

    location: Optional[LocationVariantHpjwpsOrStr] = Field(default=UNSET, alias="Location")
    """Only supported for instances in Local Zones. If the source instance is not in a Local Zone, omit this parameter.
    To create local snapshots in the same Local Zone as the source instance, specify local. To create regional snapshots
    in the parent Region of the Local Zone, specify regional or omit this parameter. Default value: regional"""


class ActionCreateSnapshotsRequestDict(TypedDict):
    action: Literal["CreateSnapshots"]
    version: Literal["2016-11-15"]
    description: NotRequired[str]
    instance_specification: InstanceSpecificationDict
    outpost_arn: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
    copy_tags_from_source: NotRequired[CopyTagsFromSourceOrStr]
    location: NotRequired[LocationVariantHpjwpsOrStr]
