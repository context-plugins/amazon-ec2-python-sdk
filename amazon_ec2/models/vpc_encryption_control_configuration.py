from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.egress_only_internet_gateway_exclusion import EgressOnlyInternetGatewayExclusionOrStr
from .enums.elastic_file_system_exclusion import ElasticFileSystemExclusionOrStr
from .enums.internet_gateway_exclusion import InternetGatewayExclusionOrStr
from .enums.lambda_exclusion import LambdaExclusionOrStr
from .enums.mode_vpc_encryption_control import ModeVpcEncryptionControlOrStr
from .enums.nat_gateway_exclusion import NatGatewayExclusionOrStr
from .enums.virtual_private_gateway_exclusion import VirtualPrivateGatewayExclusionOrStr
from .enums.vpc_lattice_exclusion import VpcLatticeExclusionOrStr
from .enums.vpc_peering_exclusion import VpcPeeringExclusionOrStr


class VpcEncryptionControlConfiguration(SdkBaseModel):
    mode: ModeVpcEncryptionControlOrStr = Field(alias="Mode")
    """The encryption mode for the VPC Encryption Control configuration."""

    internet_gateway_exclusion: Optional[InternetGatewayExclusionOrStr] = Field(
        default=UNSET, alias="InternetGatewayExclusion"
    )
    """Specifies whether to exclude internet gateway traffic from encryption enforcement."""

    egress_only_internet_gateway_exclusion: Optional[EgressOnlyInternetGatewayExclusionOrStr] = Field(
        default=UNSET, alias="EgressOnlyInternetGatewayExclusion"
    )
    """Specifies whether to exclude egress-only internet gateway traffic from encryption enforcement."""

    nat_gateway_exclusion: Optional[NatGatewayExclusionOrStr] = Field(default=UNSET, alias="NatGatewayExclusion")
    """Specifies whether to exclude NAT gateway traffic from encryption enforcement."""

    virtual_private_gateway_exclusion: Optional[VirtualPrivateGatewayExclusionOrStr] = Field(
        default=UNSET, alias="VirtualPrivateGatewayExclusion"
    )
    """Specifies whether to exclude virtual private gateway traffic from encryption enforcement."""

    vpc_peering_exclusion: Optional[VpcPeeringExclusionOrStr] = Field(default=UNSET, alias="VpcPeeringExclusion")
    """Specifies whether to exclude VPC peering connection traffic from encryption enforcement."""

    lambda_exclusion: Optional[LambdaExclusionOrStr] = Field(default=UNSET, alias="LambdaExclusion")
    """Specifies whether to exclude Lambda function traffic from encryption enforcement."""

    vpc_lattice_exclusion: Optional[VpcLatticeExclusionOrStr] = Field(default=UNSET, alias="VpcLatticeExclusion")
    """Specifies whether to exclude VPC Lattice traffic from encryption enforcement."""

    elastic_file_system_exclusion: Optional[ElasticFileSystemExclusionOrStr] = Field(
        default=UNSET, alias="ElasticFileSystemExclusion"
    )
    """Specifies whether to exclude Elastic File System traffic from encryption enforcement."""


class VpcEncryptionControlConfigurationDict(TypedDict):
    mode: ModeVpcEncryptionControlOrStr
    internet_gateway_exclusion: NotRequired[InternetGatewayExclusionOrStr]
    egress_only_internet_gateway_exclusion: NotRequired[EgressOnlyInternetGatewayExclusionOrStr]
    nat_gateway_exclusion: NotRequired[NatGatewayExclusionOrStr]
    virtual_private_gateway_exclusion: NotRequired[VirtualPrivateGatewayExclusionOrStr]
    vpc_peering_exclusion: NotRequired[VpcPeeringExclusionOrStr]
    lambda_exclusion: NotRequired[LambdaExclusionOrStr]
    vpc_lattice_exclusion: NotRequired[VpcLatticeExclusionOrStr]
    elastic_file_system_exclusion: NotRequired[ElasticFileSystemExclusionOrStr]
