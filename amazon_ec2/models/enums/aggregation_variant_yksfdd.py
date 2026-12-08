from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AggregationVariantYksfdd(str, Enum):
    """The aggregation setting for the application status check. When set to included, the result of this check
    contributes to the instance-level application status reported by DescribeApplicationStatus. When set to excluded,
    the check runs independently and does not affect the instance-level status. Valid values: included | excluded."""

    INCLUDED = "included"
    EXCLUDED = "excluded"

    __str__ = str.__str__


AggregationVariantYksfddOrStr: TypeAlias = Annotated[
    AggregationVariantYksfdd | str, open_enum_validator(AggregationVariantYksfdd)
]
