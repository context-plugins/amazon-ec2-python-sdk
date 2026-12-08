from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionModifyIdFormatRequest(SdkBaseModel):
    action: Literal["ModifyIdFormat"] = Field(default="ModifyIdFormat", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    resource: str = Field(alias="Resource")
    """The type of resource: bundle | conversion-task | customer-gateway | dhcp-options | elastic-ip-allocation |
    elastic-ip-association | export-task | flow-log | image | import-task | internet-gateway | network-acl |
    network-acl-association | network-interface | network-interface-attachment | prefix-list | route-table |
    route-table-association | security-group | subnet | subnet-cidr-block-association | vpc | vpc-cidr-block-association
    | vpc-endpoint | vpc-peering-connection | vpn-connection | vpn-gateway. Alternatively, use the all-current option to
    include all resource types that are currently wit"""

    use_long_ids: bool = Field(alias="UseLongIds")
    """Indicate whether the resource should use longer IDs (17-character IDs)."""


class ActionModifyIdFormatRequestDict(TypedDict):
    action: Literal["ModifyIdFormat"]
    version: Literal["2016-11-15"]
    resource: str
    use_long_ids: bool
