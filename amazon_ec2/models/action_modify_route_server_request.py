from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.persist_routes_variant_gntmdw import PersistRoutesVariantGntmdwOrStr


class ActionModifyRouteServerRequest(SdkBaseModel):
    action: Literal["ModifyRouteServer"] = Field(default="ModifyRouteServer", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    route_server_id: str = Field(alias="RouteServerId")
    """The ID of the route server to modify."""

    persist_routes: Optional[PersistRoutesVariantGntmdwOrStr] = Field(default=UNSET, alias="PersistRoutes")
    """Specifies whether to persist routes after all BGP sessions are terminated. enable: Routes will be persisted in
    FIB and RIB after all BGP sessions are terminated. disable: Routes will not be persisted in FIB and RIB after all
    BGP sessions are terminated. reset: If a route server has persisted routes due to all BGP sessions having ended,
    reset will withdraw all routes and reset route server to an empty FIB and RIB."""

    persist_routes_duration: Optional[int] = Field(default=UNSET, alias="PersistRoutesDuration")
    """The number of minutes a route server will wait after BGP is re-established to unpersist the routes in the FIB and
    RIB. Value must be in the range of 1-5. Required if PersistRoutes is enabled. If you set the duration to 1 minute,
    then when your network appliance re-establishes BGP with route server, it has 1 minute to relearn it's adjacent
    network and advertise those routes to route server before route server resumes normal functionality. In most cases,
    1 minute is probably sufficient. If, however, you have concerns that your BGP network may not be capable of fully
    re-establishing and re-learni"""

    sns_notifications_enabled: Optional[bool] = Field(default=UNSET, alias="SnsNotificationsEnabled")
    """Specifies whether to enable SNS notifications for route server events. Enabling SNS notifications persists BGP
    status changes to an SNS topic provisioned by Amazon Web Services."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionModifyRouteServerRequestDict(TypedDict):
    action: Literal["ModifyRouteServer"]
    version: Literal["2016-11-15"]
    route_server_id: str
    persist_routes: NotRequired[PersistRoutesVariantGntmdwOrStr]
    persist_routes_duration: NotRequired[int]
    sns_notifications_enabled: NotRequired[bool]
    dry_run: NotRequired[bool]
