from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateTrafficMirrorFilterRequest(SdkBaseModel):
    action: Literal["CreateTrafficMirrorFilter"] = Field(default="CreateTrafficMirrorFilter", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the Traffic Mirror filter."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to assign to a Traffic Mirror filter."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see How to ensure idempotency."""


class ActionCreateTrafficMirrorFilterRequestDict(TypedDict):
    action: Literal["CreateTrafficMirrorFilter"]
    version: Literal["2016-11-15"]
    description: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
    client_token: NotRequired[str]
