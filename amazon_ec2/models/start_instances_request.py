from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartInstancesRequest(SdkBaseModel):
    instance_ids: list[str] = Field(alias="InstanceIds")
    """The IDs of the instances."""

    additional_info: Optional[str] = Field(default=UNSET, alias="AdditionalInfo")
    """Reserved."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class StartInstancesRequestDict(TypedDict):
    instance_ids: list[str]
    additional_info: NotRequired[str]
    dry_run: NotRequired[bool]
