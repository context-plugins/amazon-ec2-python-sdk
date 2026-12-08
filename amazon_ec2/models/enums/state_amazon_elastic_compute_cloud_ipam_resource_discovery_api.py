from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudIpamResourceDiscoveryApi(str, Enum):
    """The lifecycle state of the association when you associate or disassociate a resource discovery.
    associate-in-progress - Resource discovery is being associated. associate-complete - Resource discovery association
    is complete. associate-failed - Resource discovery association has failed. disassociate-in-progress - Resource
    discovery is being disassociated. disassociate-complete - Resource discovery disassociation is complete.
    disassociate-failed - Resource discovery disassociation has failed. isolate-in-progress - Amazon Web Services
    account that created the resource discovery association has be"""

    ASSOCIATE_IN_PROGRESS = "associate-in-progress"
    ASSOCIATE_COMPLETE = "associate-complete"
    ASSOCIATE_FAILED = "associate-failed"
    DISASSOCIATE_IN_PROGRESS = "disassociate-in-progress"
    DISASSOCIATE_COMPLETE = "disassociate-complete"
    DISASSOCIATE_FAILED = "disassociate-failed"
    ISOLATE_IN_PROGRESS = "isolate-in-progress"
    ISOLATE_COMPLETE = "isolate-complete"
    RESTORE_IN_PROGRESS = "restore-in-progress"

    __str__ = str.__str__


StateAmazonElasticComputeCloudIpamResourceDiscoveryApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudIpamResourceDiscoveryApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudIpamResourceDiscoveryApi),
]
