from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.protocol_amazon_elastic_compute_cloud_network_insights_path_api import (
    ProtocolAmazonElasticComputeCloudNetworkInsightsPathApiOrStr,
)
from .path_request_filter import PathRequestFilter, PathRequestFilterDict
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateNetworkInsightsPathRequest(SdkBaseModel):
    action: Literal["CreateNetworkInsightsPath"] = Field(default="CreateNetworkInsightsPath", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    source_ip: Optional[str] = Field(default=UNSET, alias="SourceIp")
    """The IP address of the source."""

    destination_ip: Optional[str] = Field(default=UNSET, alias="DestinationIp")
    """The IP address of the destination."""

    source: str = Field(alias="Source")
    """The ID or ARN of the source. If the resource is in another account, you must specify an ARN."""

    destination: Optional[str] = Field(default=UNSET, alias="Destination")
    """The ID or ARN of the destination. If the resource is in another account, you must specify an ARN."""

    protocol: ProtocolAmazonElasticComputeCloudNetworkInsightsPathApiOrStr = Field(alias="Protocol")
    """The protocol."""

    destination_port: Optional[int] = Field(default=UNSET, alias="DestinationPort")
    """The destination port."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to add to the path."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    client_token: str = Field(alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see How to ensure idempotency."""

    filter_at_source: Optional[PathRequestFilter] = Field(default=UNSET, alias="FilterAtSource")
    filter_at_destination: Optional[PathRequestFilter] = Field(default=UNSET, alias="FilterAtDestination")


class ActionCreateNetworkInsightsPathRequestDict(TypedDict):
    action: Literal["CreateNetworkInsightsPath"]
    version: Literal["2016-11-15"]
    source_ip: NotRequired[str]
    destination_ip: NotRequired[str]
    source: str
    destination: NotRequired[str]
    protocol: ProtocolAmazonElasticComputeCloudNetworkInsightsPathApiOrStr
    destination_port: NotRequired[int]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
    client_token: str
    filter_at_source: NotRequired[PathRequestFilterDict]
    filter_at_destination: NotRequired[PathRequestFilterDict]
