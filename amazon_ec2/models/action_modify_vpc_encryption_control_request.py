from __future__ import annotations

from typing import Literal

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


class ActionModifyVpcEncryptionControlRequest(SdkBaseModel):
    action: Literal["ModifyVpcEncryptionControl"] = Field(default="ModifyVpcEncryptionControl", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    vpc_encryption_control_id: str = Field(alias="VpcEncryptionControlId")
    """The ID of the VPC Encryption Control resource to modify."""

    mode: Optional[ModeVpcEncryptionControlOrStr] = Field(default=UNSET, alias="Mode")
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


class ActionModifyVpcEncryptionControlRequestDict(TypedDict):
    action: Literal["ModifyVpcEncryptionControl"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    vpc_encryption_control_id: str
    mode: NotRequired[ModeVpcEncryptionControlOrStr]
    internet_gateway_exclusion: NotRequired[InternetGatewayExclusionOrStr]
    egress_only_internet_gateway_exclusion: NotRequired[EgressOnlyInternetGatewayExclusionOrStr]
    nat_gateway_exclusion: NotRequired[NatGatewayExclusionOrStr]
    virtual_private_gateway_exclusion: NotRequired[VirtualPrivateGatewayExclusionOrStr]
    vpc_peering_exclusion: NotRequired[VpcPeeringExclusionOrStr]
    lambda_exclusion: NotRequired[LambdaExclusionOrStr]
    vpc_lattice_exclusion: NotRequired[VpcLatticeExclusionOrStr]
    elastic_file_system_exclusion: NotRequired[ElasticFileSystemExclusionOrStr]
