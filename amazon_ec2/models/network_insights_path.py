from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.protocol_amazon_elastic_compute_cloud_network_insights_path_api import (
    ProtocolAmazonElasticComputeCloudNetworkInsightsPathApiOrStr,
)
from .path_filter import PathFilter, PathFilterDict
from .tag_model import TagModel, TagModelDict


class NetworkInsightsPath(SdkBaseModel):
    network_insights_path_id: Optional[str] = Field(default=UNSET, alias="NetworkInsightsPathId")
    """The ID of the path."""

    network_insights_path_arn: Optional[str] = Field(default=UNSET, alias="NetworkInsightsPathArn")
    """The Amazon Resource Name (ARN) of the path."""

    created_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedDate")
    """The time stamp when the path was created."""

    source: Optional[str] = Field(default=UNSET, alias="Source")
    """The ID of the source."""

    destination: Optional[str] = Field(default=UNSET, alias="Destination")
    """The ID of the destination."""

    source_arn: Optional[str] = Field(default=UNSET, alias="SourceArn")
    """The Amazon Resource Name (ARN) of the source."""

    destination_arn: Optional[str] = Field(default=UNSET, alias="DestinationArn")
    """The Amazon Resource Name (ARN) of the destination."""

    source_ip: Optional[str] = Field(default=UNSET, alias="SourceIp")
    """The IP address of the source."""

    destination_ip: Optional[str] = Field(default=UNSET, alias="DestinationIp")
    """The IP address of the destination."""

    protocol: Optional[ProtocolAmazonElasticComputeCloudNetworkInsightsPathApiOrStr] = Field(
        default=UNSET, alias="Protocol"
    )
    """The protocol."""

    destination_port: Optional[int] = Field(default=UNSET, alias="DestinationPort")
    """The destination port."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags associated with the path."""

    filter_at_source: Optional[PathFilter] = Field(default=UNSET, alias="FilterAtSource")
    filter_at_destination: Optional[PathFilter] = Field(default=UNSET, alias="FilterAtDestination")


class NetworkInsightsPathDict(TypedDict):
    network_insights_path_id: NotRequired[str]
    network_insights_path_arn: NotRequired[str]
    created_date: NotRequired[RFC3339DateTime]
    source: NotRequired[str]
    destination: NotRequired[str]
    source_arn: NotRequired[str]
    destination_arn: NotRequired[str]
    source_ip: NotRequired[str]
    destination_ip: NotRequired[str]
    protocol: NotRequired[ProtocolAmazonElasticComputeCloudNetworkInsightsPathApiOrStr]
    destination_port: NotRequired[int]
    tags: NotRequired[list[TagModelDict]]
    filter_at_source: NotRequired[PathFilterDict]
    filter_at_destination: NotRequired[PathFilterDict]
