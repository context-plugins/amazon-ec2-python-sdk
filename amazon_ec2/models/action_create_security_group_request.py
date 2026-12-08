from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateSecurityGroupRequest(SdkBaseModel):
    action: Literal["CreateSecurityGroup"] = Field(default="CreateSecurityGroup", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    description: str = Field(alias="Description")
    """A description for the security group. Constraints: Up to 255 characters in length Valid characters: a-z, A-Z,
    0-9, spaces, and ._-:/()#,@[]+=&;{}!$*"""

    group_name: str = Field(alias="GroupName")
    """The name of the security group. Names are case-insensitive and must be unique within the VPC. Constraints: Up to
    255 characters in length. Can't start with sg-. Valid characters: a-z, A-Z, 0-9, spaces, and
    ._-:/()#,@[]+=&;{}!$*"""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC. Required for a nondefault VPC."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to assign to the security group."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateSecurityGroupRequestDict(TypedDict):
    action: Literal["CreateSecurityGroup"]
    version: Literal["2016-11-15"]
    description: str
    group_name: str
    vpc_id: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
