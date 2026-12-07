from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StreamClassStreamgroupsRequest(str, Enum):
    """The target stream quality for sessions that are hosted in this stream group. Set a stream class that is
    appropriate to the type of content that you're streaming. Stream class determines the type of computing resources
    Amazon GameLift Streams uses and impacts the cost of streaming. The following options are available: A stream class
    can be one of the following: gen6n_pro_win2022 (NVIDIA, pro) Supports applications with extremely high 3D scene
    complexity which require maximum resources. Runs applications on Microsoft Windows Server 2022 Base and supports
    DirectX 12. Compatible with Unreal Engine"""

    GEN4N_HIGH = "gen4n_high"
    GEN4N_ULTRA = "gen4n_ultra"
    GEN4N_WIN2022 = "gen4n_win2022"
    GEN5N_HIGH = "gen5n_high"
    GEN5N_ULTRA = "gen5n_ultra"
    GEN5N_WIN2022 = "gen5n_win2022"
    GEN6N_SMALL = "gen6n_small"
    GEN6N_MEDIUM = "gen6n_medium"
    GEN6N_HIGH = "gen6n_high"
    GEN6N_ULTRA = "gen6n_ultra"
    GEN6N_ULTRA_WIN2022 = "gen6n_ultra_win2022"
    GEN6N_PRO = "gen6n_pro"
    GEN6N_PRO_WIN2022 = "gen6n_pro_win2022"
    GEN6N_SMALL_WIN2022 = "gen6n_small_win2022"
    GEN6N_MEDIUM_WIN2022 = "gen6n_medium_win2022"
    GEN6E_PRO = "gen6e_pro"
    GEN6E_PRO_WIN2022 = "gen6e_pro_win2022"

    __str__ = str.__str__


StreamClassStreamgroupsRequestOrStr: TypeAlias = Annotated[
    StreamClassStreamgroupsRequest | str, open_enum_validator(StreamClassStreamgroupsRequest)
]
