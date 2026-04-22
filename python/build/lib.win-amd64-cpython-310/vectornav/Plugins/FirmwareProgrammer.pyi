"""
FirmwareProgrammer Module
"""
from __future__ import annotations
import typing
import vectornav
import vectornav.Registers.System
__all__: list[str] = ['FirmwareUpdater']
class FirmwareUpdater:
    class File:
        filePath: ...
        processor: FirmwareUpdater.Processor
        @typing.overload
        def __init__(self) -> None:
            ...
        @typing.overload
        def __init__(self, arg0: ..., arg1: FirmwareUpdater.Processor) -> None:
            ...
    class Params:
        bootloaderBaudRate: vectornav.Registers.System.BaudRate.BaudRates
        firmwareBaudRate: vectornav.Registers.System.BaudRate.BaudRates
        @typing.overload
        def __init__(self) -> None:
            ...
        @typing.overload
        def __init__(self, arg0: vectornav.Registers.System.BaudRate.BaudRates, arg1: vectornav.Registers.System.BaudRate.BaudRates) -> None:
            ...
    class Processor:
        """
        Members:
        
          Imu
        
          Gnss
        
          Nav
        
          Poll
        """
        Gnss: typing.ClassVar[FirmwareUpdater.Processor]  # value = <Processor.Gnss: 1>
        Imu: typing.ClassVar[FirmwareUpdater.Processor]  # value = <Processor.Imu: 2>
        Nav: typing.ClassVar[FirmwareUpdater.Processor]  # value = <Processor.Nav: 0>
        Poll: typing.ClassVar[FirmwareUpdater.Processor]  # value = <Processor.Poll: 63>
        __members__: typing.ClassVar[dict[str, FirmwareUpdater.Processor]]  # value = {'Imu': <Processor.Imu: 2>, 'Gnss': <Processor.Gnss: 1>, 'Nav': <Processor.Nav: 0>, 'Poll': <Processor.Poll: 63>}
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
    @staticmethod
    @typing.overload
    def updateFirmware(*args, **kwargs) -> None:
        ...
    def __init__(self) -> None:
        ...
    @typing.overload
    def updateFirmware(self, arg0: vectornav.Sensor, arg1: ..., arg2: ...) -> None:
        ...
