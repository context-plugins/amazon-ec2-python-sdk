from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Dimension(str, Enum):
    """The name of the dimension to filter by."""

    RESOURCE_REGION = "resource-region"
    AVAILABILITY_ZONE_ID = "availability-zone-id"
    ACCOUNT_ID = "account-id"
    ACCOUNT_NAME = "account-name"
    INSTANCE_FAMILY = "instance-family"
    INSTANCE_TYPE = "instance-type"
    INSTANCE_PLATFORM = "instance-platform"
    RESERVATION_ARN = "reservation-arn"
    RESERVATION_ID = "reservation-id"
    RESERVATION_TYPE = "reservation-type"
    RESERVATION_CREATE_TIMESTAMP = "reservation-create-timestamp"
    RESERVATION_START_TIMESTAMP = "reservation-start-timestamp"
    RESERVATION_END_TIMESTAMP = "reservation-end-timestamp"
    RESERVATION_END_DATE_TYPE = "reservation-end-date-type"
    TENANCY = "tenancy"
    RESERVATION_STATE = "reservation-state"
    RESERVATION_INSTANCE_MATCH_CRITERIA = "reservation-instance-match-criteria"
    RESERVATION_UNUSED_FINANCIAL_OWNER = "reservation-unused-financial-owner"

    __str__ = str.__str__


DimensionOrStr: TypeAlias = Annotated[Dimension | str, open_enum_validator(Dimension)]
