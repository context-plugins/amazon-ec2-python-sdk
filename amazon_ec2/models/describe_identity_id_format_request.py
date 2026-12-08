from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeIdentityIdFormatRequest(SdkBaseModel):
    resource: Optional[str] = Field(default=UNSET, alias="Resource")
    """The type of resource: bundle | conversion-task | customer-gateway | dhcp-options | elastic-ip-allocation |
    elastic-ip-association | export-task | flow-log | image | import-task | instance | internet-gateway | network-acl |
    network-acl-association | network-interface | network-interface-attachment | prefix-list | reservation | route-table
    | route-table-association | security-group | snapshot | subnet | subnet-cidr-block-association | volume | vpc |
    vpc-cidr-block-association | vpc-endpoint | vpc-peering-connection | vpn-connection | vpn-gateway"""

    principal_arn: str = Field(alias="PrincipalArn")
    """The ARN of the principal, which can be an IAM role, IAM user, or the root user."""


class DescribeIdentityIdFormatRequestDict(TypedDict):
    resource: NotRequired[str]
    principal_arn: str
