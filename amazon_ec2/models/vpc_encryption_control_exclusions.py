from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_encryption_control_exclusion import VpcEncryptionControlExclusion, VpcEncryptionControlExclusionDict


class VpcEncryptionControlExclusions(SdkBaseModel):
    internet_gateway: Optional[VpcEncryptionControlExclusion] = Field(default=UNSET, alias="InternetGateway")
    egress_only_internet_gateway: Optional[VpcEncryptionControlExclusion] = Field(
        default=UNSET, alias="EgressOnlyInternetGateway"
    )
    nat_gateway: Optional[VpcEncryptionControlExclusion] = Field(default=UNSET, alias="NatGateway")
    virtual_private_gateway: Optional[VpcEncryptionControlExclusion] = Field(
        default=UNSET, alias="VirtualPrivateGateway"
    )
    vpc_peering: Optional[VpcEncryptionControlExclusion] = Field(default=UNSET, alias="VpcPeering")
    lambda_: Optional[VpcEncryptionControlExclusion] = Field(default=UNSET, alias="Lambda")
    vpc_lattice: Optional[VpcEncryptionControlExclusion] = Field(default=UNSET, alias="VpcLattice")
    elastic_file_system: Optional[VpcEncryptionControlExclusion] = Field(default=UNSET, alias="ElasticFileSystem")


class VpcEncryptionControlExclusionsDict(TypedDict):
    internet_gateway: NotRequired[VpcEncryptionControlExclusionDict]
    egress_only_internet_gateway: NotRequired[VpcEncryptionControlExclusionDict]
    nat_gateway: NotRequired[VpcEncryptionControlExclusionDict]
    virtual_private_gateway: NotRequired[VpcEncryptionControlExclusionDict]
    vpc_peering: NotRequired[VpcEncryptionControlExclusionDict]
    lambda_: NotRequired[VpcEncryptionControlExclusionDict]
    vpc_lattice: NotRequired[VpcEncryptionControlExclusionDict]
    elastic_file_system: NotRequired[VpcEncryptionControlExclusionDict]
