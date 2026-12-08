from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeIdFormatRequest(SdkBaseModel):
    action: Literal["DescribeIdFormat"] = Field(default="DescribeIdFormat", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    resource: Optional[str] = Field(default=UNSET, alias="Resource")
    """The type of resource: bundle | conversion-task | customer-gateway | dhcp-options | elastic-ip-allocation |
    elastic-ip-association | export-task | flow-log | image | import-task | instance | internet-gateway | network-acl |
    network-acl-association | network-interface | network-interface-attachment | prefix-list | reservation | route-table
    | route-table-association | security-group | snapshot | subnet | subnet-cidr-block-association | volume | vpc |
    vpc-cidr-block-association | vpc-endpoint | vpc-peering-connection | vpn-connection | vpn-gateway"""


class ActionDescribeIdFormatRequestDict(TypedDict):
    action: Literal["DescribeIdFormat"]
    version: Literal["2016-11-15"]
    resource: NotRequired[str]
