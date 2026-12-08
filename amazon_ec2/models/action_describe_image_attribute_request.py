from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_amazon_elastic_compute_cloud_image_attribute_api import (
    AttributeAmazonElasticComputeCloudImageAttributeApiOrStr,
)


class ActionDescribeImageAttributeRequest(SdkBaseModel):
    action: Literal["DescribeImageAttribute"] = Field(default="DescribeImageAttribute", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    attribute: AttributeAmazonElasticComputeCloudImageAttributeApiOrStr = Field(alias="Attribute")
    """The AMI attribute. Note: The blockDeviceMapping attribute is deprecated. Using this attribute returns the
    Client.AuthFailure error. To get information about the block device mappings for an AMI, describe the image
    instead."""

    image_id: str = Field(alias="ImageId")
    """The ID of the AMI."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeImageAttributeRequestDict(TypedDict):
    action: Literal["DescribeImageAttribute"]
    version: Literal["2016-11-15"]
    attribute: AttributeAmazonElasticComputeCloudImageAttributeApiOrStr
    image_id: str
    dry_run: NotRequired[bool]
