from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.group import GroupOrStr


class LaunchPermission(SdkBaseModel):
    organization_arn: Optional[str] = Field(default=UNSET, alias="OrganizationArn")
    """The Amazon Resource Name (ARN) of an organization."""

    organizational_unit_arn: Optional[str] = Field(default=UNSET, alias="OrganizationalUnitArn")
    """The Amazon Resource Name (ARN) of an organizational unit (OU)."""

    user_id: Optional[str] = Field(default=UNSET, alias="UserId")
    """The Amazon Web Services account ID. Constraints: Up to 10 000 account IDs can be specified in a single
    request."""

    group: Optional[GroupOrStr] = Field(default=UNSET, alias="Group")
    """The name of the group."""


class LaunchPermissionDict(TypedDict):
    organization_arn: NotRequired[str]
    organizational_unit_arn: NotRequired[str]
    user_id: NotRequired[str]
    group: NotRequired[GroupOrStr]
