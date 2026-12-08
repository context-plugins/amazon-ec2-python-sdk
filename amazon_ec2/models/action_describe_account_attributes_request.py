from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_name import AttributeNameOrStr


class ActionDescribeAccountAttributesRequest(SdkBaseModel):
    action: Literal["DescribeAccountAttributes"] = Field(default="DescribeAccountAttributes", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    attribute_names: Optional[list[AttributeNameOrStr]] = Field(default=UNSET, alias="AttributeNames")
    """The account attribute names."""


class ActionDescribeAccountAttributesRequestDict(TypedDict):
    action: Literal["DescribeAccountAttributes"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    attribute_names: NotRequired[list[AttributeNameOrStr]]
