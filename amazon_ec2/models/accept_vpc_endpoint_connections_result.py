from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .unsuccessful_item import UnsuccessfulItem, UnsuccessfulItemDict


class AcceptVpcEndpointConnectionsResult(SdkBaseModel):
    unsuccessful: Optional[list[UnsuccessfulItem]] = Field(default=UNSET, alias="Unsuccessful")
    """Information about the interface endpoints that were not accepted, if applicable."""


class AcceptVpcEndpointConnectionsResultDict(TypedDict):
    unsuccessful: NotRequired[list[UnsuccessfulItemDict]]
