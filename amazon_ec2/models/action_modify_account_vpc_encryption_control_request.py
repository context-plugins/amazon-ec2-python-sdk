from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.egress_only_internet_gateway_enable import EgressOnlyInternetGatewayEnableOrStr
from .enums.elastic_file_system_enable import ElasticFileSystemEnableOrStr
from .enums.internet_gateway_enable import InternetGatewayEnableOrStr
from .enums.lambda_enable import LambdaEnableOrStr
from .enums.mode_variant_gpfqsh import ModeVariantGpfqshOrStr
from .enums.nat_gateway_enable import NatGatewayEnableOrStr
from .enums.virtual_private_gateway_enable import VirtualPrivateGatewayEnableOrStr
from .enums.vpc_lattice_enable import VpcLatticeEnableOrStr
from .enums.vpc_peering_enable import VpcPeeringEnableOrStr


class ActionModifyAccountVpcEncryptionControlRequest(SdkBaseModel):
    action: Literal["ModifyAccountVpcEncryptionControl"] = Field(
        default="ModifyAccountVpcEncryptionControl", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    mode: Optional[ModeVariantGpfqshOrStr] = Field(default=UNSET, alias="Mode")
    """The encryption mode for the account encryption control configuration."""

    internet_gateway: Optional[InternetGatewayEnableOrStr] = Field(default=UNSET, alias="InternetGateway")
    """Specifies whether to exclude internet gateway resource from account-level encryption enforcement."""

    egress_only_internet_gateway: Optional[EgressOnlyInternetGatewayEnableOrStr] = Field(
        default=UNSET, alias="EgressOnlyInternetGateway"
    )
    """Specifies whether to exclude egress-only internet gateway resource from account-level encryption enforcement."""

    nat_gateway: Optional[NatGatewayEnableOrStr] = Field(default=UNSET, alias="NatGateway")
    """Specifies whether to exclude NAT gateway resource from account-level encryption enforcement."""

    virtual_private_gateway: Optional[VirtualPrivateGatewayEnableOrStr] = Field(
        default=UNSET, alias="VirtualPrivateGateway"
    )
    """Specifies whether to exclude virtual private gateway resource from account-level encryption enforcement."""

    vpc_peering: Optional[VpcPeeringEnableOrStr] = Field(default=UNSET, alias="VpcPeering")
    """Specifies whether to exclude VPC peering connection resource from account-level encryption enforcement."""

    lambda_: Optional[LambdaEnableOrStr] = Field(default=UNSET, alias="Lambda")
    """Specifies whether to exclude Lambda service from account-level encryption enforcement."""

    vpc_lattice: Optional[VpcLatticeEnableOrStr] = Field(default=UNSET, alias="VpcLattice")
    """Specifies whether to exclude VPC Lattice service from account-level encryption enforcement."""

    elastic_file_system: Optional[ElasticFileSystemEnableOrStr] = Field(default=UNSET, alias="ElasticFileSystem")
    """Specifies whether to exclude Elastic File System service from account-level encryption enforcement."""


class ActionModifyAccountVpcEncryptionControlRequestDict(TypedDict):
    action: Literal["ModifyAccountVpcEncryptionControl"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    mode: NotRequired[ModeVariantGpfqshOrStr]
    internet_gateway: NotRequired[InternetGatewayEnableOrStr]
    egress_only_internet_gateway: NotRequired[EgressOnlyInternetGatewayEnableOrStr]
    nat_gateway: NotRequired[NatGatewayEnableOrStr]
    virtual_private_gateway: NotRequired[VirtualPrivateGatewayEnableOrStr]
    vpc_peering: NotRequired[VpcPeeringEnableOrStr]
    lambda_: NotRequired[LambdaEnableOrStr]
    vpc_lattice: NotRequired[VpcLatticeEnableOrStr]
    elastic_file_system: NotRequired[ElasticFileSystemEnableOrStr]
