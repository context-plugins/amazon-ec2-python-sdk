from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.route_installation_status import RouteInstallationStatusOrStr


class RouteServerRouteInstallationDetail(SdkBaseModel):
    route_table_id: Optional[str] = Field(default=UNSET, alias="RouteTableId")
    """The ID of the route table where the route is being installed."""

    route_installation_status: Optional[RouteInstallationStatusOrStr] = Field(
        default=UNSET, alias="RouteInstallationStatus"
    )
    """The current installation status of the route in the route table."""

    route_installation_status_reason: Optional[str] = Field(default=UNSET, alias="RouteInstallationStatusReason")
    """The reason for the current installation status of the route."""


class RouteServerRouteInstallationDetailDict(TypedDict):
    route_table_id: NotRequired[str]
    route_installation_status: NotRequired[RouteInstallationStatusOrStr]
    route_installation_status_reason: NotRequired[str]
