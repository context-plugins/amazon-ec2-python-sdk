from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .unsuccessful_item import UnsuccessfulItem, UnsuccessfulItemDict


class DeleteVpcEndpointServiceConfigurationsResult(SdkBaseModel):
    unsuccessful: Optional[list[UnsuccessfulItem]] = Field(default=UNSET, alias="Unsuccessful")
    """Information about the service configurations that were not deleted, if applicable."""


class DeleteVpcEndpointServiceConfigurationsResultDict(TypedDict):
    unsuccessful: NotRequired[list[UnsuccessfulItemDict]]
