from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_route_server_bfd_status import StatusRouteServerBfdStatusOrStr


class RouteServerBfdStatus(SdkBaseModel):
    status: Optional[StatusRouteServerBfdStatusOrStr] = Field(default=UNSET, alias="Status")
    """The operational status of the BFD session."""


class RouteServerBfdStatusDict(TypedDict):
    status: NotRequired[StatusRouteServerBfdStatusOrStr]
