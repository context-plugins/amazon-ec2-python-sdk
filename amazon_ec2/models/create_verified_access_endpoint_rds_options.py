from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.protocol_amazon_elastic_compute_cloud_verified_access_endpoint_api import (
    ProtocolAmazonElasticComputeCloudVerifiedAccessEndpointApiOrStr,
)


class CreateVerifiedAccessEndpointRdsOptions(SdkBaseModel):
    protocol: Optional[ProtocolAmazonElasticComputeCloudVerifiedAccessEndpointApiOrStr] = Field(
        default=UNSET, alias="Protocol"
    )
    """The protocol."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port."""

    rds_db_instance_arn: Optional[str] = Field(default=UNSET, alias="RdsDbInstanceArn")
    """The ARN of the RDS instance."""

    rds_db_cluster_arn: Optional[str] = Field(default=UNSET, alias="RdsDbClusterArn")
    """The ARN of the DB cluster."""

    rds_db_proxy_arn: Optional[str] = Field(default=UNSET, alias="RdsDbProxyArn")
    """The ARN of the RDS proxy."""

    rds_endpoint: Optional[str] = Field(default=UNSET, alias="RdsEndpoint")
    """The RDS endpoint."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """The IDs of the subnets. You can specify only one subnet per Availability Zone."""


class CreateVerifiedAccessEndpointRdsOptionsDict(TypedDict):
    protocol: NotRequired[ProtocolAmazonElasticComputeCloudVerifiedAccessEndpointApiOrStr]
    port: NotRequired[int]
    rds_db_instance_arn: NotRequired[str]
    rds_db_cluster_arn: NotRequired[str]
    rds_db_proxy_arn: NotRequired[str]
    rds_endpoint: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
