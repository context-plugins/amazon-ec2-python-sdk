from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudSpotDatafeedSubscriptionApi(str, Enum):
    """The state of the Spot Instance data feed subscription."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"

    __str__ = str.__str__


StateAmazonElasticComputeCloudSpotDatafeedSubscriptionApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudSpotDatafeedSubscriptionApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudSpotDatafeedSubscriptionApi),
]
