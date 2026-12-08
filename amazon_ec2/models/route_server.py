from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.persist_routes_state import PersistRoutesStateOrStr
from .enums.state_route_server import StateRouteServerOrStr
from .tag_model import TagModel, TagModelDict


class RouteServer(SdkBaseModel):
    route_server_id: Optional[str] = Field(default=UNSET, alias="RouteServerId")
    """The unique identifier of the route server."""

    amazon_side_asn: Optional[int] = Field(default=UNSET, alias="AmazonSideAsn")
    """The Border Gateway Protocol (BGP) Autonomous System Number (ASN) for the appliance. Valid values are from 1 to
    4294967295. We recommend using a private ASN in the 64512–65534 (16-bit ASN) or 4200000000–4294967294 (32-bit ASN)
    range."""

    state: Optional[StateRouteServerOrStr] = Field(default=UNSET, alias="State")
    """The current state of the route server."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the route server."""

    persist_routes_state: Optional[PersistRoutesStateOrStr] = Field(default=UNSET, alias="PersistRoutesState")
    """The current state of route persistence for the route server."""

    persist_routes_duration: Optional[int] = Field(default=UNSET, alias="PersistRoutesDuration")
    """The number of minutes a route server will wait after BGP is re-established to unpersist the routes in the FIB and
    RIB. Value must be in the range of 1-5. The default value is 1. Only valid if persistRoutesState is 'enabled'. If
    you set the duration to 1 minute, then when your network appliance re-establishes BGP with route server, it has 1
    minute to relearn it's adjacent network and advertise those routes to route server before route server resumes
    normal functionality. In most cases, 1 minute is probably sufficient. If, however, you have concerns that your BGP
    network may not be capable of fu"""

    sns_notifications_enabled: Optional[bool] = Field(default=UNSET, alias="SnsNotificationsEnabled")
    """Indicates whether SNS notifications are enabled for the route server. Enabling SNS notifications persists BGP
    status changes to an SNS topic provisioned by Amazon Web Services."""

    sns_topic_arn: Optional[str] = Field(default=UNSET, alias="SnsTopicArn")
    """The ARN of the SNS topic where notifications are published."""


class RouteServerDict(TypedDict):
    route_server_id: NotRequired[str]
    amazon_side_asn: NotRequired[int]
    state: NotRequired[StateRouteServerOrStr]
    tags: NotRequired[list[TagModelDict]]
    persist_routes_state: NotRequired[PersistRoutesStateOrStr]
    persist_routes_duration: NotRequired[int]
    sns_notifications_enabled: NotRequired[bool]
    sns_topic_arn: NotRequired[str]
