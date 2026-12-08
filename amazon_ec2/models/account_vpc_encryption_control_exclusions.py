from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.egress_only_internet_gateway_amazon_elastic_compute_cloud_operations_api import (
    EgressOnlyInternetGatewayAmazonElasticComputeCloudOperationsApiOrStr,
)
from .enums.elastic_file_system import ElasticFileSystemOrStr
from .enums.internet_gateway_amazon_elastic_compute_cloud_operations_api import (
    InternetGatewayAmazonElasticComputeCloudOperationsApiOrStr,
)
from .enums.lambda_model import LambdaModelOrStr
from .enums.nat_gateway_amazon_elastic_compute_cloud_operations_api import (
    NatGatewayAmazonElasticComputeCloudOperationsApiOrStr,
)
from .enums.virtual_private_gateway import VirtualPrivateGatewayOrStr
from .enums.vpc_lattice import VpcLatticeOrStr
from .enums.vpc_peering import VpcPeeringOrStr


class AccountVpcEncryptionControlExclusions(SdkBaseModel):
    internet_gateway: Optional[InternetGatewayAmazonElasticComputeCloudOperationsApiOrStr] = Field(
        default=UNSET, alias="InternetGateway"
    )
    """The exclusion configuration for internet gateway resource."""

    egress_only_internet_gateway: Optional[
        EgressOnlyInternetGatewayAmazonElasticComputeCloudOperationsApiOrStr
    ] = Field(default=UNSET, alias="EgressOnlyInternetGateway")
    """The exclusion configuration for egress-only internet gateway resource."""

    nat_gateway: Optional[NatGatewayAmazonElasticComputeCloudOperationsApiOrStr] = Field(
        default=UNSET, alias="NatGateway"
    )
    """The exclusion configuration for NAT gateway resource."""

    virtual_private_gateway: Optional[VirtualPrivateGatewayOrStr] = Field(default=UNSET, alias="VirtualPrivateGateway")
    """The exclusion configuration for virtual private gateway resource."""

    vpc_peering: Optional[VpcPeeringOrStr] = Field(default=UNSET, alias="VpcPeering")
    """The exclusion configuration for VPC peering connection resource."""

    lambda_: Optional[LambdaModelOrStr] = Field(default=UNSET, alias="Lambda")
    """The exclusion configuration for Lambda service."""

    vpc_lattice: Optional[VpcLatticeOrStr] = Field(default=UNSET, alias="VpcLattice")
    """The exclusion configuration for VPC Lattice service."""

    elastic_file_system: Optional[ElasticFileSystemOrStr] = Field(default=UNSET, alias="ElasticFileSystem")
    """The exclusion configuration for Elastic File System service."""


class AccountVpcEncryptionControlExclusionsDict(TypedDict):
    internet_gateway: NotRequired[InternetGatewayAmazonElasticComputeCloudOperationsApiOrStr]
    egress_only_internet_gateway: NotRequired[EgressOnlyInternetGatewayAmazonElasticComputeCloudOperationsApiOrStr]
    nat_gateway: NotRequired[NatGatewayAmazonElasticComputeCloudOperationsApiOrStr]
    virtual_private_gateway: NotRequired[VirtualPrivateGatewayOrStr]
    vpc_peering: NotRequired[VpcPeeringOrStr]
    lambda_: NotRequired[LambdaModelOrStr]
    vpc_lattice: NotRequired[VpcLatticeOrStr]
    elastic_file_system: NotRequired[ElasticFileSystemOrStr]
