from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_amazon_elastic_compute_cloud_instance_attribute_api import (
    AttributeAmazonElasticComputeCloudInstanceAttributeApiOrStr,
)


class DescribeInstanceAttributeRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance."""

    attribute: AttributeAmazonElasticComputeCloudInstanceAttributeApiOrStr = Field(alias="Attribute")
    """The instance attribute. Note that the enaSupport attribute is not supported."""


class DescribeInstanceAttributeRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    instance_id: str
    attribute: AttributeAmazonElasticComputeCloudInstanceAttributeApiOrStr
