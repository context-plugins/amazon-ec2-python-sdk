from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonElasticComputeCloudFleetApi(str, Enum):
    """The fleet type. The default value is maintain. maintain - The EC2 Fleet places an asynchronous request for your
    desired capacity, and continues to maintain your desired Spot capacity by replenishing interrupted Spot Instances.
    request - The EC2 Fleet places an asynchronous one-time request for your desired capacity, but does submit Spot
    requests in alternative capacity pools if Spot capacity is unavailable, and does not maintain Spot capacity if Spot
    Instances are interrupted. instant - The EC2 Fleet places a synchronous one-time request for your desired capacity,
    and returns errors for any in"""

    REQUEST = "request"
    MAINTAIN = "maintain"
    INSTANT = "instant"

    __str__ = str.__str__


TypeAmazonElasticComputeCloudFleetApiOrStr: TypeAlias = Annotated[
    TypeAmazonElasticComputeCloudFleetApi | str, open_enum_validator(TypeAmazonElasticComputeCloudFleetApi)
]
