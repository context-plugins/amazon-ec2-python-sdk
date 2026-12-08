from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.persist_routes import PersistRoutesOrStr
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateRouteServerRequest(SdkBaseModel):
    action: Literal["CreateRouteServer"] = Field(default="CreateRouteServer", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    amazon_side_asn: int = Field(alias="AmazonSideAsn")
    """The private Autonomous System Number (ASN) for the Amazon side of the BGP session. Valid values are from 1 to
    4294967295. We recommend using a private ASN in the 64512–65534 (16-bit ASN) or 4200000000–4294967294 (32-bit ASN)
    range."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier to ensure idempotency of the request."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    persist_routes: Optional[PersistRoutesOrStr] = Field(default=UNSET, alias="PersistRoutes")
    """Indicates whether routes should be persisted after all BGP sessions are terminated."""

    persist_routes_duration: Optional[int] = Field(default=UNSET, alias="PersistRoutesDuration")
    """The number of minutes a route server will wait after BGP is re-established to unpersist the routes in the FIB and
    RIB. Value must be in the range of 1-5. Required if PersistRoutes is enabled. If you set the duration to 1 minute,
    then when your network appliance re-establishes BGP with route server, it has 1 minute to relearn it's adjacent
    network and advertise those routes to route server before route server resumes normal functionality. In most cases,
    1 minute is probably sufficient. If, however, you have concerns that your BGP network may not be capable of fully
    re-establishing and re-learni"""

    sns_notifications_enabled: Optional[bool] = Field(default=UNSET, alias="SnsNotificationsEnabled")
    """Indicates whether SNS notifications should be enabled for route server events. Enabling SNS notifications
    persists BGP status changes to an SNS topic provisioned by Amazon Web Services."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the route server during creation."""


class ActionCreateRouteServerRequestDict(TypedDict):
    action: Literal["CreateRouteServer"]
    version: Literal["2016-11-15"]
    amazon_side_asn: int
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
    persist_routes: NotRequired[PersistRoutesOrStr]
    persist_routes_duration: NotRequired[int]
    sns_notifications_enabled: NotRequired[bool]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
