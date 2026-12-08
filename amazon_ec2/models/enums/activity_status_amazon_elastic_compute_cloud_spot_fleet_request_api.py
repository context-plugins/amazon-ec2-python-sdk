from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActivityStatusAmazonElasticComputeCloudSpotFleetRequestApi(str, Enum):
    """The progress of the Spot Fleet request. If there is an error, the status is error. After all requests are placed,
    the status is pending_fulfillment. If the size of the fleet is equal to or greater than its target capacity, the
    status is fulfilled. If the size of the fleet is decreased, the status is pending_termination while Spot Instances
    are terminating."""

    ERROR = "error"
    PENDING_FULFILLMENT = "pending_fulfillment"
    PENDING_TERMINATION = "pending_termination"
    FULFILLED = "fulfilled"

    __str__ = str.__str__


ActivityStatusAmazonElasticComputeCloudSpotFleetRequestApiOrStr: TypeAlias = Annotated[
    ActivityStatusAmazonElasticComputeCloudSpotFleetRequestApi | str,
    open_enum_validator(ActivityStatusAmazonElasticComputeCloudSpotFleetRequestApi),
]
