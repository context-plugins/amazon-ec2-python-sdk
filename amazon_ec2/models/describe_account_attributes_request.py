from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_name import AttributeNameOrStr


class DescribeAccountAttributesRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    attribute_names: Optional[list[AttributeNameOrStr]] = Field(default=UNSET, alias="AttributeNames")
    """The account attribute names."""


class DescribeAccountAttributesRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    attribute_names: NotRequired[list[AttributeNameOrStr]]
