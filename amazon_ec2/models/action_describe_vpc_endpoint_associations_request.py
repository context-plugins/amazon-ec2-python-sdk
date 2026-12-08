from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeVpcEndpointAssociationsRequest(SdkBaseModel):
    action: Literal["DescribeVpcEndpointAssociations"] = Field(
        default="DescribeVpcEndpointAssociations", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    vpc_endpoint_ids: Optional[list[str]] = Field(default=UNSET, alias="VpcEndpointIds")
    """The IDs of the VPC endpoints."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. vpc-endpoint-id - The ID of the VPC endpoint. associated-resource-accessibility - The association
    state. When the state is accessible, it returns AVAILABLE. When the state is inaccessible, it returns PENDING or
    FAILED. association-id - The ID of the VPC endpoint association. associated-resource-id - The ID of the associated
    resource configuration. service-network-arn - The Amazon Resource Name (ARN) of the associated service network. Only
    VPC endpoints of type service network will be returned. resource-configuration-group-arn - The Amazon Resource Name
    (ARN) of the resource config"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum page size."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token."""


class ActionDescribeVpcEndpointAssociationsRequestDict(TypedDict):
    action: Literal["DescribeVpcEndpointAssociations"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    vpc_endpoint_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
