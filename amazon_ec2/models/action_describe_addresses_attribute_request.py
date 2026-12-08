from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_amazon_elastic_compute_cloud_operations_api import (
    AttributeAmazonElasticComputeCloudOperationsApiOrStr,
)


class ActionDescribeAddressesAttributeRequest(SdkBaseModel):
    action: Literal["DescribeAddressesAttribute"] = Field(default="DescribeAddressesAttribute", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    allocation_ids: Optional[list[str]] = Field(default=UNSET, alias="AllocationIds")
    """[EC2-VPC] The allocation IDs."""

    attribute: Optional[AttributeAmazonElasticComputeCloudOperationsApiOrStr] = Field(default=UNSET, alias="Attribute")
    """The attribute of the IP address."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeAddressesAttributeRequestDict(TypedDict):
    action: Literal["DescribeAddressesAttribute"]
    version: Literal["2016-11-15"]
    allocation_ids: NotRequired[list[str]]
    attribute: NotRequired[AttributeAmazonElasticComputeCloudOperationsApiOrStr]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    dry_run: NotRequired[bool]
