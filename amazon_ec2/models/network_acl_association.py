from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkAclAssociation(SdkBaseModel):
    network_acl_association_id: Optional[str] = Field(default=UNSET, alias="NetworkAclAssociationId")
    """The ID of the association between a network ACL and a subnet."""

    network_acl_id: Optional[str] = Field(default=UNSET, alias="NetworkAclId")
    """The ID of the network ACL."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet."""


class NetworkAclAssociationDict(TypedDict):
    network_acl_association_id: NotRequired[str]
    network_acl_id: NotRequired[str]
    subnet_id: NotRequired[str]
