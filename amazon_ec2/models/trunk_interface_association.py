from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.interface_protocol import InterfaceProtocolOrStr
from .tag_model import TagModel, TagModelDict


class TrunkInterfaceAssociation(SdkBaseModel):
    association_id: Optional[str] = Field(default=UNSET, alias="AssociationId")
    """The ID of the association."""

    branch_interface_id: Optional[str] = Field(default=UNSET, alias="BranchInterfaceId")
    """The ID of the branch network interface."""

    trunk_interface_id: Optional[str] = Field(default=UNSET, alias="TrunkInterfaceId")
    """The ID of the trunk network interface."""

    interface_protocol: Optional[InterfaceProtocolOrStr] = Field(default=UNSET, alias="InterfaceProtocol")
    """The interface protocol. Valid values are VLAN and GRE."""

    vlan_id: Optional[int] = Field(default=UNSET, alias="VlanId")
    """The ID of the VLAN when you use the VLAN protocol."""

    gre_key: Optional[int] = Field(default=UNSET, alias="GreKey")
    """The application key when you use the GRE protocol."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the trunk interface association."""


class TrunkInterfaceAssociationDict(TypedDict):
    association_id: NotRequired[str]
    branch_interface_id: NotRequired[str]
    trunk_interface_id: NotRequired[str]
    interface_protocol: NotRequired[InterfaceProtocolOrStr]
    vlan_id: NotRequired[int]
    gre_key: NotRequired[int]
    tags: NotRequired[list[TagModelDict]]
