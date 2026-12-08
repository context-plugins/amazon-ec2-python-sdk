from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Service(str, Enum):
    """The Amazon Web Services service associated with the IP address."""

    NAT_GATEWAY = "nat-gateway"
    DATABASE_MIGRATION_SERVICE = "database-migration-service"
    REDSHIFT = "redshift"
    ELASTIC_CONTAINER_SERVICE = "elastic-container-service"
    RELATIONAL_DATABASE_SERVICE = "relational-database-service"
    SITE_TO_SITE_VPN = "site-to-site-vpn"
    LOAD_BALANCER = "load-balancer"
    GLOBAL_ACCELERATOR = "global-accelerator"
    CLOUDFRONT = "cloudfront"
    OTHER = "other"

    __str__ = str.__str__


ServiceOrStr: TypeAlias = Annotated[Service | str, open_enum_validator(Service)]
