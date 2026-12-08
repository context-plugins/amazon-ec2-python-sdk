from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_type_specification_request import InstanceTypeSpecificationRequest, InstanceTypeSpecificationRequestDict


class ActionReplaceImageInstanceTypeSpecificationRequest(SdkBaseModel):
    action: Literal["ReplaceImageInstanceTypeSpecification"] = Field(
        default="ReplaceImageInstanceTypeSpecification", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    image_id: str = Field(alias="ImageId")
    """The ID of the AMI."""

    instance_type_specification: Optional[InstanceTypeSpecificationRequest] = Field(
        default=UNSET, alias="InstanceTypeSpecification"
    )
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionReplaceImageInstanceTypeSpecificationRequestDict(TypedDict):
    action: Literal["ReplaceImageInstanceTypeSpecification"]
    version: Literal["2016-11-15"]
    image_id: str
    instance_type_specification: NotRequired[InstanceTypeSpecificationRequestDict]
    dry_run: NotRequired[bool]
