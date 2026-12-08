from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VolumeTypeAmazonElasticComputeCloudVolumeApi(str, Enum):
    """The volume type. This parameter can be one of the following values: General Purpose SSD: gp2 | gp3 Provisioned
    IOPS SSD: io1 | io2 Throughput Optimized HDD: st1 Cold HDD: sc1 Magnetic: standard Throughput Optimized HDD (st1)
    and Cold HDD (sc1) volumes can't be used as boot volumes. For more information, see Amazon EBS volume types in the
    Amazon EBS User Guide. Default: gp2"""

    STANDARD = "standard"
    IO1 = "io1"
    IO2 = "io2"
    GP2 = "gp2"
    SC1 = "sc1"
    ST1 = "st1"
    GP3 = "gp3"

    __str__ = str.__str__


VolumeTypeAmazonElasticComputeCloudVolumeApiOrStr: TypeAlias = Annotated[
    VolumeTypeAmazonElasticComputeCloudVolumeApi | str,
    open_enum_validator(VolumeTypeAmazonElasticComputeCloudVolumeApi),
]
