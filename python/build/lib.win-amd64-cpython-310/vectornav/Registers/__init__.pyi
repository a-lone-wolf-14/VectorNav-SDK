"""
Registers submodule
"""
from __future__ import annotations
import typing
from . import Attitude
from . import GNSS
from . import GNSSCompass
from . import HardSoftIronEstimator
from . import Heave
from . import IMU
from . import INS
from . import System
from . import VelocityAiding
from . import WorldMagGravityModel
__all__: list[str] = ['Attitude', 'ConfigurationRegister', 'GNSS', 'GNSSCompass', 'HardSoftIronEstimator', 'Heave', 'IMU', 'INS', 'MeasurementRegister', 'Register', 'System', 'VelocityAiding', 'WorldMagGravityModel']
class ConfigurationRegister(Register):
    __hash__: typing.ClassVar[None] = None
    def __eq__(self, arg0: ConfigurationRegister) -> bool:
        ...
    def toReadCommand(self) -> ...:
        ...
    def toWriteCommand(self) -> ... | None:
        ...
class MeasurementRegister(Register):
    def toReadCommand(self) -> ...:
        ...
class Register:
    pass
