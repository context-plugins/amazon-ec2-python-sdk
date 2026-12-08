from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .unsuccessful_item import UnsuccessfulItem, UnsuccessfulItemDict


class DeleteVpcEndpointsResult(SdkBaseModel):
    unsuccessful: Optional[list[UnsuccessfulItem]] = Field(default=UNSET, alias="Unsuccessful")
    """Information about the VPC endpoints that were not successfully deleted."""


class DeleteVpcEndpointsResultDict(TypedDict):
    unsuccessful: NotRequired[list[UnsuccessfulItemDict]]
