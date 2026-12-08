from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_acl_association import NetworkAclAssociation, NetworkAclAssociationDict
from .network_acl_entry import NetworkAclEntry, NetworkAclEntryDict
from .tag_model import TagModel, TagModelDict


class NetworkAcl(SdkBaseModel):
    associations: Optional[list[NetworkAclAssociation]] = Field(default=UNSET, alias="Associations")
    """Any associations between the network ACL and your subnets"""

    entries: Optional[list[NetworkAclEntry]] = Field(default=UNSET, alias="Entries")
    """The entries (rules) in the network ACL."""

    is_default: Optional[bool] = Field(default=UNSET, alias="IsDefault")
    """Indicates whether this is the default network ACL for the VPC."""

    network_acl_id: Optional[str] = Field(default=UNSET, alias="NetworkAclId")
    """The ID of the network ACL."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the network ACL."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC for the network ACL."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the network ACL."""


class NetworkAclDict(TypedDict):
    associations: NotRequired[list[NetworkAclAssociationDict]]
    entries: NotRequired[list[NetworkAclEntryDict]]
    is_default: NotRequired[bool]
    network_acl_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    vpc_id: NotRequired[str]
    owner_id: NotRequired[str]
