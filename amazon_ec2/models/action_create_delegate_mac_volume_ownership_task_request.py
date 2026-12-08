from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateDelegateMacVolumeOwnershipTaskRequest(SdkBaseModel):
    action: Literal["CreateDelegateMacVolumeOwnershipTask"] = Field(
        default="CreateDelegateMacVolumeOwnershipTask", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring Idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_id: str = Field(alias="InstanceId")
    """The ID of the Amazon EC2 Mac instance."""

    mac_credentials: str = Field(alias="MacCredentials")
    """Specifies the following credentials: Internal disk administrative user Username - Only the default administrative
    user (aws-managed-user) is supported and it is used by default. You can't specify a different administrative user.
    Password - If you did not change the default password for aws-managed-user, specify the default password, which is
    blank. Otherwise, specify your password. Amazon EBS root volume administrative user Username - If you did not change
    the default administrative user, specify ec2-user. Otherwise, specify the username for your administrative user.
    Password - Specify the pas"""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to assign to the volume ownership delegation task."""


class ActionCreateDelegateMacVolumeOwnershipTaskRequestDict(TypedDict):
    action: Literal["CreateDelegateMacVolumeOwnershipTask"]
    version: Literal["2016-11-15"]
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
    instance_id: str
    mac_credentials: str
    tag_specifications: NotRequired[list[TagSpecificationDict]]
