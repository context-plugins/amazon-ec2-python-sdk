from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subscription import Subscription, SubscriptionDict


class DescribeAwsNetworkPerformanceMetricSubscriptionsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""

    subscriptions: Optional[list[Subscription]] = Field(default=UNSET, alias="Subscriptions")
    """Describes the current Infrastructure Performance subscriptions."""


class DescribeAwsNetworkPerformanceMetricSubscriptionsResultDict(TypedDict):
    next_token: NotRequired[str]
    subscriptions: NotRequired[list[SubscriptionDict]]
