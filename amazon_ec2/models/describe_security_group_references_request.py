from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeSecurityGroupReferencesRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    group_id: list[str] = Field(alias="GroupId")
    """The IDs of the security groups in your account."""


class DescribeSecurityGroupReferencesRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    group_id: list[str]
