"""
VelocityAiding Submodule
"""
from __future__ import annotations
import typing
import vectornav.Registers
__all__: list[str] = ['VelAidingControl', 'VelAidingMeas']
class VelAidingControl(vectornav.Registers.ConfigurationRegister):
    class VelAidEnable:
        """
        Members:
        
          Disable
        
          Enable
        """
        Disable: typing.ClassVar[VelAidingControl.VelAidEnable]  # value = <VelAidEnable.Disable: 0>
        Enable: typing.ClassVar[VelAidingControl.VelAidEnable]  # value = <VelAidEnable.Enable: 1>
        __members__: typing.ClassVar[dict[str, VelAidingControl.VelAidEnable]]  # value = {'Disable': <VelAidEnable.Disable: 0>, 'Enable': <VelAidEnable.Enable: 1>}
        def __eq__(self, other: typing.Any) -> bool:
            ...
        def __getstate__(self) -> int:
            ...
        def __hash__(self) -> int:
            ...
        def __index__(self) -> int:
            ...
        def __init__(self, value: typing.SupportsInt) -> None:
            ...
        def __int__(self) -> int:
            ...
        def __ne__(self, other: typing.Any) -> bool:
            ...
        def __repr__(self) -> str:
            ...
        def __setstate__(self, state: typing.SupportsInt) -> None:
            ...
        def __str__(self) -> str:
            ...
        @property
        def name(self) -> str:
            ...
        @property
        def value(self) -> int:
            ...
    velAidEnable: ... | None
    def __init__(self) -> None:
        ...
    @property
    def resv(self) -> float | None:
        ...
    @resv.setter
    def resv(self, arg0: typing.SupportsFloat | None) -> None:
        ...
    @property
    def velUncertTuning(self) -> float | None:
        ...
    @velUncertTuning.setter
    def velUncertTuning(self, arg0: typing.SupportsFloat | None) -> None:
        ...
class VelAidingMeas(vectornav.Registers.ConfigurationRegister):
    def __init__(self) -> None:
        ...
    @property
    def velocityX(self) -> float | None:
        ...
    @velocityX.setter
    def velocityX(self, arg0: typing.SupportsFloat | None) -> None:
        ...
    @property
    def velocityY(self) -> float | None:
        ...
    @velocityY.setter
    def velocityY(self, arg0: typing.SupportsFloat | None) -> None:
        ...
    @property
    def velocityZ(self) -> float | None:
        ...
    @velocityZ.setter
    def velocityZ(self, arg0: typing.SupportsFloat | None) -> None:
        ...
