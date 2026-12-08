from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceManaged(str, Enum):
    """The service that manages the elastic IP address. The only option supported today is alb."""

    ALB = "alb"
    NLB = "nlb"
    RNAT = "rnat"
    RDS = "rds"

    __str__ = str.__str__


ServiceManagedOrStr: TypeAlias = Annotated[ServiceManaged | str, open_enum_validator(ServiceManaged)]
