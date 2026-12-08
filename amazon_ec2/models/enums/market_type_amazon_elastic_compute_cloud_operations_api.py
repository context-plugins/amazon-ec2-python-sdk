from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MarketTypeAmazonElasticComputeCloudOperationsApi(str, Enum):
    """The capacity market to score."""

    ON_DEMAND = "on-demand"
    SPOT = "spot"

    __str__ = str.__str__


MarketTypeAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    MarketTypeAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(MarketTypeAmazonElasticComputeCloudOperationsApi),
]
