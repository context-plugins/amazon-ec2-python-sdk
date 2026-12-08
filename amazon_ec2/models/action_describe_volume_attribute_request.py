from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_auto_enable_io import AttributeAutoEnableIoOrStr


class ActionDescribeVolumeAttributeRequest(SdkBaseModel):
    action: Literal["DescribeVolumeAttribute"] = Field(default="DescribeVolumeAttribute", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    attribute: AttributeAutoEnableIoOrStr = Field(alias="Attribute")
    """The attribute of the volume. This parameter is required."""

    volume_id: str = Field(alias="VolumeId")
    """The ID of the volume."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeVolumeAttributeRequestDict(TypedDict):
    action: Literal["DescribeVolumeAttribute"]
    version: Literal["2016-11-15"]
    attribute: AttributeAutoEnableIoOrStr
    volume_id: str
    dry_run: NotRequired[bool]
