"""
VectorNav Python SDK
"""
from __future__ import annotations
import datetime
import typing
from . import Plugins
from . import Registers
from . import VnTypes
__all__: list[str] = ['AccessDenied', 'AlreadyConnected', 'AsciiHeader', 'AsciiMessage', 'AsyncError', 'AsyncOutputEnable', 'BinaryHeader', 'BufferFull', 'ByteBuffer', 'CommandQueueFull', 'CommandResent', 'CompositeData', 'Error', 'ErrorBufferOverflow', 'FbMetadata', 'FbPacketHeader', 'FileDoesNotExist', 'FileOpenFailed', 'FilePaths', 'FileReadFailed', 'FileWriteFailed', 'FirmwareUpdate', 'GenericCommand', 'HardFault', 'InsufficientBaudRate', 'InvalidAccessPrimaryBuffer', 'InvalidChecksum', 'InvalidCommand', 'InvalidParameter', 'InvalidPortName', 'InvalidRegister', 'KnownAccelerationDisturbance', 'KnownMagneticDisturbance', 'MeasurementQueueFull', 'MessageSubscriberCapacityReached', 'NotEnoughParameters', 'OutputBufferOverflow', 'Packet', 'PacketDetails', 'PacketQueue', 'PacketQueueFull', 'PacketQueueNull', 'PacketQueueOverrun', 'PacketQueue_Interface', 'ParsingFailed', 'Path', 'Plugins', 'PortName', 'PrimaryBufferFull', 'ReceivedByteBufferFull', 'ReceivedInvalidResponse', 'ReceivedUnexpectedMessage', 'RegisterList', 'Registers', 'Reset', 'ResponseTimeout', 'RestoreFactorySettings', 'Sensor', 'Sensor_Base', 'SerialBufferOverflow', 'SerialPortClosed', 'SerialReadFailed', 'SerialWriteFailed', 'SetFilterBias', 'SetInitialHeading', 'TooManyParameters', 'UnauthorizedAccess', 'UnexpectedSerialError', 'UnsupportedBaudRate', 'VnTypes', 'WatchdogReset', 'WriteSettings', 'calculateCRC', 'calculateChecksum', 'frameVnAsciiString', 'now']
class AccessDenied(Exception):
    pass
class AlreadyConnected(Exception):
    pass
class AsciiHeader:
    @typing.overload
    def __init__(self) -> None:
        ...
    @typing.overload
    def __init__(self, arg0: str) -> None:
        ...
    def __repr__(self) -> str:
        ...
class AsciiMessage:
    @typing.overload
    def __init__(self) -> None:
        ...
    @typing.overload
    def __init__(self, arg0: str) -> None:
        ...
    def __repr__(self) -> str:
        ...
class AsyncError:
    error: Error
    message: ...
    timestamp: datetime.timedelta
    def __init__(self) -> None:
        ...
    def __repr__(self) -> str:
        ...
class AsyncOutputEnable(GenericCommand):
    class State:
        """
        Members:
        
          Disable
        
          Enable
        """
        Disable: typing.ClassVar[AsyncOutputEnable.State]  # value = <State.Disable: 0>
        Enable: typing.ClassVar[AsyncOutputEnable.State]  # value = <State.Enable: 1>
        __members__: typing.ClassVar[dict[str, AsyncOutputEnable.State]]  # value = {'Disable': <State.Disable: 0>, 'Enable': <State.Enable: 1>}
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
    def __init__(self, arg0: AsyncOutputEnable.State) -> None:
        ...
class BinaryHeader:
    def __init__(self) -> None:
        ...
class BufferFull(Exception):
    pass
class ByteBuffer:
    def __init__(self, arg0: typing.SupportsInt) -> None:
        ...
    def capacity(self) -> int:
        ...
    def getAll(self) -> bytes:
        ...
    def isEmpty(self) -> bool:
        ...
    def reset(self) -> None:
        ...
    def size(self) -> int:
        ...
class CommandQueueFull(Exception):
    pass
class CommandResent(Exception):
    pass
class CompositeData:
    class AttitudeGroup:
        quaternion: ... | None
        ypr: ... | None
        @property
        def accelNed(self) -> ... | None:
            ...
        @accelNed.setter
        def accelNed(*args, **kwargs):
            """
            (self: vectornav.CompositeData.AttitudeGroup, arg0: VN::Matrix<3,1,float> | None) -> None
            """
        @property
        def attU(self) -> float | None:
            ...
        @attU.setter
        def attU(self, arg0: typing.SupportsFloat | None) -> None:
            ...
        @property
        def dcm(self) -> ... | None:
            ...
        @dcm.setter
        def dcm(*args, **kwargs):
            """
            (self: vectornav.CompositeData.AttitudeGroup, arg0: VN::Matrix<3,3,float> | None) -> None
            """
        @property
        def heave(self) -> ... | None:
            ...
        @heave.setter
        def heave(*args, **kwargs):
            """
            (self: vectornav.CompositeData.AttitudeGroup, arg0: VN::Matrix<3,1,float> | None) -> None
            """
        @property
        def linAccelNed(self) -> ... | None:
            ...
        @linAccelNed.setter
        def linAccelNed(*args, **kwargs):
            """
            (self: vectornav.CompositeData.AttitudeGroup, arg0: VN::Matrix<3,1,float> | None) -> None
            """
        @property
        def linBodyAcc(self) -> ... | None:
            ...
        @linBodyAcc.setter
        def linBodyAcc(*args, **kwargs):
            """
            (self: vectornav.CompositeData.AttitudeGroup, arg0: VN::Matrix<3,1,float> | None) -> None
            """
        @property
        def magNed(self) -> ... | None:
            ...
        @magNed.setter
        def magNed(*args, **kwargs):
            """
            (self: vectornav.CompositeData.AttitudeGroup, arg0: VN::Matrix<3,1,float> | None) -> None
            """
        @property
        def yprU(self) -> ... | None:
            ...
        @yprU.setter
        def yprU(*args, **kwargs):
            """
            (self: vectornav.CompositeData.AttitudeGroup, arg0: VN::Matrix<3,1,float> | None) -> None
            """
    class Gnss2Group:
        gnss2Dop: ... | None
        gnss2PosLla: ... | None
        gnss2RawMeas: ... | None
        gnss2SatInfo: ... | None
        gnss2Status: ... | None
        gnss2TimeInfo: ... | None
        gnss2TimeUtc: ... | None
        gps2Tow: ... | None
        @property
        def gnss2AltMsl(self) -> float | None:
            ...
        @gnss2AltMsl.setter
        def gnss2AltMsl(self, arg0: typing.SupportsFloat | None) -> None:
            ...
        @property
        def gnss2Fix(self) -> int | None:
            ...
        @gnss2Fix.setter
        def gnss2Fix(self, arg0: typing.SupportsInt | None) -> None:
            ...
        @property
        def gnss2NumSats(self) -> int | None:
            ...
        @gnss2NumSats.setter
        def gnss2NumSats(self, arg0: typing.SupportsInt | None) -> None:
            ...
        @property
        def gnss2PosEcef(self) -> ... | None:
            ...
        @gnss2PosEcef.setter
        def gnss2PosEcef(*args, **kwargs):
            """
            (self: vectornav.CompositeData.Gnss2Group, arg0: VN::Matrix<3,1,double> | None) -> None
            """
        @property
        def gnss2PosUncertainty(self) -> ... | None:
            ...
        @gnss2PosUncertainty.setter
        def gnss2PosUncertainty(*args, **kwargs):
            """
            (self: vectornav.CompositeData.Gnss2Group, arg0: VN::Matrix<3,1,float> | None) -> None
            """
        @property
        def gnss2TimeUncertainty(self) -> float | None:
            ...
        @gnss2TimeUncertainty.setter
        def gnss2TimeUncertainty(self, arg0: typing.SupportsFloat | None) -> None:
            ...
        @property
        def gnss2VelEcef(self) -> ... | None:
            ...
        @gnss2VelEcef.setter
        def gnss2VelEcef(*args, **kwargs):
            """
            (self: vectornav.CompositeData.Gnss2Group, arg0: VN::Matrix<3,1,float> | None) -> None
            """
        @property
        def gnss2VelNed(self) -> ... | None:
            ...
        @gnss2VelNed.setter
        def gnss2VelNed(*args, **kwargs):
            """
            (self: vectornav.CompositeData.Gnss2Group, arg0: VN::Matrix<3,1,float> | None) -> None
            """
        @property
        def gnss2VelUncertainty(self) -> float | None:
            ...
        @gnss2VelUncertainty.setter
        def gnss2VelUncertainty(self, arg0: typing.SupportsFloat | None) -> None:
            ...
        @property
        def gps2Week(self) -> int | None:
            ...
        @gps2Week.setter
        def gps2Week(self, arg0: typing.SupportsInt | None) -> None:
            ...
    class GnssGroup:
        gnss1Dop: ... | None
        gnss1PosLla: ... | None
        gnss1RawMeas: ... | None
        gnss1SatInfo: ... | None
        gnss1Status: ... | None
        gnss1TimeInfo: ... | None
        gnss1TimeUtc: ... | None
        gps1Tow: ... | None
        @property
        def gnss1AltMsl(self) -> float | None:
            ...
        @gnss1AltMsl.setter
        def gnss1AltMsl(self, arg0: typing.SupportsFloat | None) -> None:
            ...
        @property
        def gnss1Fix(self) -> int | None:
            ...
        @gnss1Fix.setter
        def gnss1Fix(self, arg0: typing.SupportsInt | None) -> None:
            ...
        @property
        def gnss1NumSats(self) -> int | None:
            ...
        @gnss1NumSats.setter
        def gnss1NumSats(self, arg0: typing.SupportsInt | None) -> None:
            ...
        @property
        def gnss1PosEcef(self) -> ... | None:
            ...
        @gnss1PosEcef.setter
        def gnss1PosEcef(*args, **kwargs):
            """
            (self: vectornav.CompositeData.GnssGroup, arg0: VN::Matrix<3,1,double> | None) -> None
            """
        @property
        def gnss1PosUncertainty(self) -> ... | None:
            ...
        @gnss1PosUncertainty.setter
        def gnss1PosUncertainty(*args, **kwargs):
            """
            (self: vectornav.CompositeData.GnssGroup, arg0: VN::Matrix<3,1,float> | None) -> None
            """
        @property
        def gnss1TimeUncertainty(self) -> float | None:
            ...
        @gnss1TimeUncertainty.setter
        def gnss1TimeUncertainty(self, arg0: typing.SupportsFloat | None) -> None:
            ...
        @property
        def gnss1VelEcef(self) -> ... | None:
            ...
        @gnss1VelEcef.setter
        def gnss1VelEcef(*args, **kwargs):
            """
            (self: vectornav.CompositeData.GnssGroup, arg0: VN::Matrix<3,1,float> | None) -> None
            """
        @property
        def gnss1VelNed(self) -> ... | None:
            ...
        @gnss1VelNed.setter
        def gnss1VelNed(*args, **kwargs):
            """
            (self: vectornav.CompositeData.GnssGroup, arg0: VN::Matrix<3,1,float> | None) -> None
            """
        @property
        def gnss1VelUncertainty(self) -> float | None:
            ...
        @gnss1VelUncertainty.setter
        def gnss1VelUncertainty(self, arg0: typing.SupportsFloat | None) -> None:
            ...
        @property
        def gps1Week(self) -> int | None:
            ...
        @gps1Week.setter
        def gps1Week(self, arg0: typing.SupportsInt | None) -> None:
            ...
    class ImuGroup:
        deltaTheta: ... | None
        imuStatus: ... | None
        @property
        def accel(self) -> ... | None:
            ...
        @accel.setter
        def accel(*args, **kwargs):
            """
            (self: vectornav.CompositeData.ImuGroup, arg0: VN::Matrix<3,1,float> | None) -> None
            """
        @property
        def angularRate(self) -> ... | None:
            ...
        @angularRate.setter
        def angularRate(*args, **kwargs):
            """
            (self: vectornav.CompositeData.ImuGroup, arg0: VN::Matrix<3,1,float> | None) -> None
            """
        @property
        def deltaVel(self) -> ... | None:
            ...
        @deltaVel.setter
        def deltaVel(*args, **kwargs):
            """
            (self: vectornav.CompositeData.ImuGroup, arg0: VN::Matrix<3,1,float> | None) -> None
            """
        @property
        def mag(self) -> ... | None:
            ...
        @mag.setter
        def mag(*args, **kwargs):
            """
            (self: vectornav.CompositeData.ImuGroup, arg0: VN::Matrix<3,1,float> | None) -> None
            """
        @property
        def pressure(self) -> float | None:
            ...
        @pressure.setter
        def pressure(self, arg0: typing.SupportsFloat | None) -> None:
            ...
        @property
        def sensSat(self) -> int | None:
            ...
        @sensSat.setter
        def sensSat(self, arg0: typing.SupportsInt | None) -> None:
            ...
        @property
        def temperature(self) -> float | None:
            ...
        @temperature.setter
        def temperature(self, arg0: typing.SupportsFloat | None) -> None:
            ...
        @property
        def uncompAccel(self) -> ... | None:
            ...
        @uncompAccel.setter
        def uncompAccel(*args, **kwargs):
            """
            (self: vectornav.CompositeData.ImuGroup, arg0: VN::Matrix<3,1,float> | None) -> None
            """
        @property
        def uncompGyro(self) -> ... | None:
            ...
        @uncompGyro.setter
        def uncompGyro(*args, **kwargs):
            """
            (self: vectornav.CompositeData.ImuGroup, arg0: VN::Matrix<3,1,float> | None) -> None
            """
        @property
        def uncompMag(self) -> ... | None:
            ...
        @uncompMag.setter
        def uncompMag(*args, **kwargs):
            """
            (self: vectornav.CompositeData.ImuGroup, arg0: VN::Matrix<3,1,float> | None) -> None
            """
    class InsGroup:
        insStatus: ... | None
        posLla: ... | None
        @property
        def accelEcef(self) -> ... | None:
            ...
        @accelEcef.setter
        def accelEcef(*args, **kwargs):
            """
            (self: vectornav.CompositeData.InsGroup, arg0: VN::Matrix<3,1,float> | None) -> None
            """
        @property
        def linAccelEcef(self) -> ... | None:
            ...
        @linAccelEcef.setter
        def linAccelEcef(*args, **kwargs):
            """
            (self: vectornav.CompositeData.InsGroup, arg0: VN::Matrix<3,1,float> | None) -> None
            """
        @property
        def magEcef(self) -> ... | None:
            ...
        @magEcef.setter
        def magEcef(*args, **kwargs):
            """
            (self: vectornav.CompositeData.InsGroup, arg0: VN::Matrix<3,1,float> | None) -> None
            """
        @property
        def posEcef(self) -> ... | None:
            ...
        @posEcef.setter
        def posEcef(*args, **kwargs):
            """
            (self: vectornav.CompositeData.InsGroup, arg0: VN::Matrix<3,1,double> | None) -> None
            """
        @property
        def posU(self) -> float | None:
            ...
        @posU.setter
        def posU(self, arg0: typing.SupportsFloat | None) -> None:
            ...
        @property
        def velBody(self) -> ... | None:
            ...
        @velBody.setter
        def velBody(*args, **kwargs):
            """
            (self: vectornav.CompositeData.InsGroup, arg0: VN::Matrix<3,1,float> | None) -> None
            """
        @property
        def velEcef(self) -> ... | None:
            ...
        @velEcef.setter
        def velEcef(*args, **kwargs):
            """
            (self: vectornav.CompositeData.InsGroup, arg0: VN::Matrix<3,1,float> | None) -> None
            """
        @property
        def velNed(self) -> ... | None:
            ...
        @velNed.setter
        def velNed(*args, **kwargs):
            """
            (self: vectornav.CompositeData.InsGroup, arg0: VN::Matrix<3,1,float> | None) -> None
            """
        @property
        def velU(self) -> float | None:
            ...
        @velU.setter
        def velU(self, arg0: typing.SupportsFloat | None) -> None:
            ...
    class TimeGroup:
        timeGps: ... | None
        timeGpsPps: ... | None
        timeGpsTow: ... | None
        timeStartup: ... | None
        timeStatus: ... | None
        timeSyncIn: ... | None
        timeUtc: ... | None
        @property
        def syncInCnt(self) -> int | None:
            ...
        @syncInCnt.setter
        def syncInCnt(self, arg0: typing.SupportsInt | None) -> None:
            ...
        @property
        def syncOutCnt(self) -> int | None:
            ...
        @syncOutCnt.setter
        def syncOutCnt(self, arg0: typing.SupportsInt | None) -> None:
            ...
        @property
        def timeGpsWeek(self) -> int | None:
            ...
        @timeGpsWeek.setter
        def timeGpsWeek(self, arg0: typing.SupportsInt | None) -> None:
            ...
    attitude: ...
    gnss: ...
    gnss2: ...
    imu: ...
    ins: ...
    time: ...
    @typing.overload
    def matchesMessage(self, arg0: ...) -> bool:
        ...
    @typing.overload
    def matchesMessage(self, arg0: Registers.System.BinaryOutput) -> bool:
        ...
class Error:
    """
    Members:
    
      HardFault
    
      SerialBufferOverflow
    
      InvalidChecksum
    
      InvalidCommand
    
      NotEnoughParameters
    
      TooManyParameters
    
      InvalidParameter
    
      InvalidRegister
    
      UnauthorizedAccess
    
      WatchdogReset
    
      OutputBufferOverflow
    
      InsufficientBaudRate
    
      ErrorBufferOverflow
    
      CommandResent
    
      CommandQueueFull
    
      ResponseTimeout
    
      ReceivedUnexpectedMessage
    
      MeasurementQueueFull
    
      PrimaryBufferFull
    
      MessageSubscriberCapacityReached
    
      ReceivedInvalidResponse
    
      InvalidAccessPrimaryBuffer
    
      BufferFull
    
      AlreadyConnected
    
      InvalidPortName
    
      AccessDenied
    
      SerialPortClosed
    
      UnsupportedBaudRate
    
      SerialReadFailed
    
      SerialWriteFailed
    
      UnexpectedSerialError
    
      ReceivedByteBufferFull
    
      ParsingFailed
    
      PacketQueueFull
    
      PacketQueueOverrun
    
      PacketQueueNull
    
      FileDoesNotExist
    
      FileOpenFailed
    
      FileReadFailed
    
      FileWriteFailed
    """
    AccessDenied: typing.ClassVar[Error]  # value = <Error.AccessDenied: 701>
    AlreadyConnected: typing.ClassVar[Error]  # value = <Error.AlreadyConnected: 608>
    BufferFull: typing.ClassVar[Error]  # value = <Error.BufferFull: 607>
    CommandQueueFull: typing.ClassVar[Error]  # value = <Error.CommandQueueFull: 302>
    CommandResent: typing.ClassVar[Error]  # value = <Error.CommandResent: 301>
    ErrorBufferOverflow: typing.ClassVar[Error]  # value = <Error.ErrorBufferOverflow: 255>
    FileDoesNotExist: typing.ClassVar[Error]  # value = <Error.FileDoesNotExist: 901>
    FileOpenFailed: typing.ClassVar[Error]  # value = <Error.FileOpenFailed: 902>
    FileReadFailed: typing.ClassVar[Error]  # value = <Error.FileReadFailed: 903>
    FileWriteFailed: typing.ClassVar[Error]  # value = <Error.FileWriteFailed: 904>
    HardFault: typing.ClassVar[Error]  # value = <Error.HardFault: 1>
    InsufficientBaudRate: typing.ClassVar[Error]  # value = <Error.InsufficientBaudRate: 12>
    InvalidAccessPrimaryBuffer: typing.ClassVar[Error]  # value = <Error.InvalidAccessPrimaryBuffer: 606>
    InvalidChecksum: typing.ClassVar[Error]  # value = <Error.InvalidChecksum: 3>
    InvalidCommand: typing.ClassVar[Error]  # value = <Error.InvalidCommand: 4>
    InvalidParameter: typing.ClassVar[Error]  # value = <Error.InvalidParameter: 7>
    InvalidPortName: typing.ClassVar[Error]  # value = <Error.InvalidPortName: 700>
    InvalidRegister: typing.ClassVar[Error]  # value = <Error.InvalidRegister: 8>
    MeasurementQueueFull: typing.ClassVar[Error]  # value = <Error.MeasurementQueueFull: 600>
    MessageSubscriberCapacityReached: typing.ClassVar[Error]  # value = <Error.MessageSubscriberCapacityReached: 603>
    NotEnoughParameters: typing.ClassVar[Error]  # value = <Error.NotEnoughParameters: 5>
    OutputBufferOverflow: typing.ClassVar[Error]  # value = <Error.OutputBufferOverflow: 11>
    PacketQueueFull: typing.ClassVar[Error]  # value = <Error.PacketQueueFull: 803>
    PacketQueueNull: typing.ClassVar[Error]  # value = <Error.PacketQueueNull: 805>
    PacketQueueOverrun: typing.ClassVar[Error]  # value = <Error.PacketQueueOverrun: 804>
    ParsingFailed: typing.ClassVar[Error]  # value = <Error.ParsingFailed: 802>
    PrimaryBufferFull: typing.ClassVar[Error]  # value = <Error.PrimaryBufferFull: 601>
    ReceivedByteBufferFull: typing.ClassVar[Error]  # value = <Error.ReceivedByteBufferFull: 801>
    ReceivedInvalidResponse: typing.ClassVar[Error]  # value = <Error.ReceivedInvalidResponse: 604>
    ReceivedUnexpectedMessage: typing.ClassVar[Error]  # value = <Error.ReceivedUnexpectedMessage: 304>
    ResponseTimeout: typing.ClassVar[Error]  # value = <Error.ResponseTimeout: 303>
    SerialBufferOverflow: typing.ClassVar[Error]  # value = <Error.SerialBufferOverflow: 2>
    SerialPortClosed: typing.ClassVar[Error]  # value = <Error.SerialPortClosed: 702>
    SerialReadFailed: typing.ClassVar[Error]  # value = <Error.SerialReadFailed: 705>
    SerialWriteFailed: typing.ClassVar[Error]  # value = <Error.SerialWriteFailed: 706>
    TooManyParameters: typing.ClassVar[Error]  # value = <Error.TooManyParameters: 6>
    UnauthorizedAccess: typing.ClassVar[Error]  # value = <Error.UnauthorizedAccess: 9>
    UnexpectedSerialError: typing.ClassVar[Error]  # value = <Error.UnexpectedSerialError: 799>
    UnsupportedBaudRate: typing.ClassVar[Error]  # value = <Error.UnsupportedBaudRate: 703>
    WatchdogReset: typing.ClassVar[Error]  # value = <Error.WatchdogReset: 10>
    __members__: typing.ClassVar[dict[str, Error]]  # value = {'HardFault': <Error.HardFault: 1>, 'SerialBufferOverflow': <Error.SerialBufferOverflow: 2>, 'InvalidChecksum': <Error.InvalidChecksum: 3>, 'InvalidCommand': <Error.InvalidCommand: 4>, 'NotEnoughParameters': <Error.NotEnoughParameters: 5>, 'TooManyParameters': <Error.TooManyParameters: 6>, 'InvalidParameter': <Error.InvalidParameter: 7>, 'InvalidRegister': <Error.InvalidRegister: 8>, 'UnauthorizedAccess': <Error.UnauthorizedAccess: 9>, 'WatchdogReset': <Error.WatchdogReset: 10>, 'OutputBufferOverflow': <Error.OutputBufferOverflow: 11>, 'InsufficientBaudRate': <Error.InsufficientBaudRate: 12>, 'ErrorBufferOverflow': <Error.ErrorBufferOverflow: 255>, 'CommandResent': <Error.CommandResent: 301>, 'CommandQueueFull': <Error.CommandQueueFull: 302>, 'ResponseTimeout': <Error.ResponseTimeout: 303>, 'ReceivedUnexpectedMessage': <Error.ReceivedUnexpectedMessage: 304>, 'MeasurementQueueFull': <Error.MeasurementQueueFull: 600>, 'PrimaryBufferFull': <Error.PrimaryBufferFull: 601>, 'MessageSubscriberCapacityReached': <Error.MessageSubscriberCapacityReached: 603>, 'ReceivedInvalidResponse': <Error.ReceivedInvalidResponse: 604>, 'InvalidAccessPrimaryBuffer': <Error.InvalidAccessPrimaryBuffer: 606>, 'BufferFull': <Error.BufferFull: 607>, 'AlreadyConnected': <Error.AlreadyConnected: 608>, 'InvalidPortName': <Error.InvalidPortName: 700>, 'AccessDenied': <Error.AccessDenied: 701>, 'SerialPortClosed': <Error.SerialPortClosed: 702>, 'UnsupportedBaudRate': <Error.UnsupportedBaudRate: 703>, 'SerialReadFailed': <Error.SerialReadFailed: 705>, 'SerialWriteFailed': <Error.SerialWriteFailed: 706>, 'UnexpectedSerialError': <Error.UnexpectedSerialError: 799>, 'ReceivedByteBufferFull': <Error.ReceivedByteBufferFull: 801>, 'ParsingFailed': <Error.ParsingFailed: 802>, 'PacketQueueFull': <Error.PacketQueueFull: 803>, 'PacketQueueOverrun': <Error.PacketQueueOverrun: 804>, 'PacketQueueNull': <Error.PacketQueueNull: 805>, 'FileDoesNotExist': <Error.FileDoesNotExist: 901>, 'FileOpenFailed': <Error.FileOpenFailed: 902>, 'FileReadFailed': <Error.FileReadFailed: 903>, 'FileWriteFailed': <Error.FileWriteFailed: 904>}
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
class ErrorBufferOverflow(Exception):
    pass
class FbMetadata:
    header: ...
    def __init__(self) -> None:
        ...
    def __repr__(self) -> str:
        ...
    @property
    def length(self) -> int:
        ...
    @length.setter
    def length(self, arg0: typing.SupportsInt) -> None:
        ...
    @property
    def timestamp(self) -> ...:
        ...
    @timestamp.setter
    def timestamp(*args, **kwargs):
        """
        (self: vectornav.FbMetadata, arg0: std::chrono::time_point<std::chrono::steady_clock,std::chrono::duration<__int64,std::ratio<1,1000000000> > >) -> None
        """
class FbPacketHeader:
    def __init__(self) -> None:
        ...
    def __repr__(self) -> str:
        ...
    @property
    def currentPacketCount(self) -> int:
        ...
    @currentPacketCount.setter
    def currentPacketCount(self, arg0: typing.SupportsInt) -> None:
        ...
    @property
    def messageId(self) -> int:
        ...
    @messageId.setter
    def messageId(self, arg0: typing.SupportsInt) -> None:
        ...
    @property
    def messageType(self) -> int:
        ...
    @messageType.setter
    def messageType(self, arg0: typing.SupportsInt) -> None:
        ...
    @property
    def payloadLength(self) -> int:
        ...
    @payloadLength.setter
    def payloadLength(self, arg0: typing.SupportsInt) -> None:
        ...
    @property
    def totalPacketCount(self) -> int:
        ...
    @totalPacketCount.setter
    def totalPacketCount(self, arg0: typing.SupportsInt) -> None:
        ...
class FileDoesNotExist(Exception):
    pass
class FileOpenFailed(Exception):
    pass
class FilePaths:
    @staticmethod
    def insert(*args, **kwargs) -> bool:
        ...
    def __init__(self) -> None:
        ...
    def clear(self) -> None:
        ...
    def empty(self) -> int:
        ...
    def full(self) -> bool:
        ...
    def pop_back(self) -> bool:
        ...
    def push_back(self, arg0: Plugins.FirmwareProgrammer.FirmwareUpdater.File) -> bool:
        ...
    def size(self) -> int:
        ...
class FileReadFailed(Exception):
    pass
class FileWriteFailed(Exception):
    pass
class FirmwareUpdate(GenericCommand):
    def __init__(self) -> None:
        ...
class GenericCommand:
    @typing.overload
    def __init__(self, arg0: GenericCommand) -> None:
        ...
    @typing.overload
    def __init__(self, commandString: ... = '', numCharToMatch: typing.SupportsInt = 3) -> None:
        ...
    def getCommandString(self) -> str:
        ...
    def getError(self) -> ... | None:
        ...
    def getResponse(self) -> str:
        ...
    def hasValidResponse(self) -> bool:
        ...
    def isAwaitingResponse(self) -> bool:
        ...
class HardFault(Exception):
    pass
class InsufficientBaudRate(Exception):
    pass
class InvalidAccessPrimaryBuffer(Exception):
    pass
class InvalidChecksum(Exception):
    pass
class InvalidCommand(Exception):
    pass
class InvalidParameter(Exception):
    pass
class InvalidPortName(Exception):
    pass
class InvalidRegister(Exception):
    pass
class KnownAccelerationDisturbance(GenericCommand):
    class State:
        """
        Members:
        
          NotPresent
        
          Present
        """
        NotPresent: typing.ClassVar[KnownAccelerationDisturbance.State]  # value = <State.NotPresent: 0>
        Present: typing.ClassVar[KnownAccelerationDisturbance.State]  # value = <State.Present: 1>
        __members__: typing.ClassVar[dict[str, KnownAccelerationDisturbance.State]]  # value = {'NotPresent': <State.NotPresent: 0>, 'Present': <State.Present: 1>}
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
    def __init__(self, arg0: ...) -> None:
        ...
class KnownMagneticDisturbance(GenericCommand):
    class State:
        """
        Members:
        
          NotPresent
        
          Present
        """
        NotPresent: typing.ClassVar[KnownMagneticDisturbance.State]  # value = <State.NotPresent: 0>
        Present: typing.ClassVar[KnownMagneticDisturbance.State]  # value = <State.Present: 1>
        __members__: typing.ClassVar[dict[str, KnownMagneticDisturbance.State]]  # value = {'NotPresent': <State.NotPresent: 0>, 'Present': <State.Present: 1>}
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
    def __init__(self, arg0: KnownMagneticDisturbance.State) -> None:
        ...
class MeasurementQueueFull(Exception):
    pass
class MessageSubscriberCapacityReached(Exception):
    pass
class NotEnoughParameters(Exception):
    pass
class OutputBufferOverflow(Exception):
    pass
class Packet:
    details: ...
    def __init__(self, arg0: typing.SupportsInt) -> None:
        ...
    def buffer(self) -> bytes:
        ...
    def length(self) -> int:
        ...
    def timestamp(self) -> ...:
        ...
class PacketDetails:
    class SyncByte:
        """
        Members:
        
          Ascii
        
          FA
        
          FB
        
          none
        """
        Ascii: typing.ClassVar[PacketDetails.SyncByte]  # value = <SyncByte.Ascii: 36>
        FA: typing.ClassVar[PacketDetails.SyncByte]  # value = <SyncByte.FA: 250>
        FB: typing.ClassVar[PacketDetails.SyncByte]  # value = <SyncByte.FB: 251>
        __members__: typing.ClassVar[dict[str, PacketDetails.SyncByte]]  # value = {'Ascii': <SyncByte.Ascii: 36>, 'FA': <SyncByte.FA: 250>, 'FB': <SyncByte.FB: 251>, 'none': <SyncByte.none: 0>}
        none: typing.ClassVar[PacketDetails.SyncByte]  # value = <SyncByte.none: 0>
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
    metadata: typing.Any
    syncByte: ...
    def __init__(self) -> None:
        ...
class PacketQueue(PacketQueue_Interface):
    class PutMode:
        """
        Members:
        
          Force
        
          Try
        
          Retry
        """
        Force: typing.ClassVar[PacketQueue.PutMode]  # value = <PutMode.Force: 1>
        Retry: typing.ClassVar[PacketQueue.PutMode]  # value = <PutMode.Retry: 3>
        Try: typing.ClassVar[PacketQueue.PutMode]  # value = <PutMode.Try: 2>
        __members__: typing.ClassVar[dict[str, PacketQueue.PutMode]]  # value = {'Force': <PutMode.Force: 1>, 'Try': <PutMode.Try: 2>, 'Retry': <PutMode.Retry: 3>}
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
    def __init__(self, arg0: ..., arg1: typing.SupportsInt) -> None:
        ...
    def capacity(self) -> int:
        ...
    def get(self) -> ... | None:
        ...
    def isEmpty(self) -> bool:
        ...
    def reset(self) -> None:
        ...
    def size(self) -> int:
        ...
class PacketQueueFull(Exception):
    pass
class PacketQueueNull(Exception):
    pass
class PacketQueueOverrun(Exception):
    pass
class PacketQueue_Interface:
    pass
class ParsingFailed(Exception):
    pass
class Path:
    @typing.overload
    def __init__(self) -> None:
        ...
    @typing.overload
    def __init__(self, arg0: str) -> None:
        ...
    def __repr__(self) -> str:
        ...
class PortName:
    @typing.overload
    def __init__(self) -> None:
        ...
    @typing.overload
    def __init__(self, arg0: str) -> None:
        ...
    def __repr__(self) -> str:
        ...
class PrimaryBufferFull(Exception):
    pass
class ReceivedByteBufferFull(Exception):
    pass
class ReceivedInvalidResponse(Exception):
    pass
class ReceivedUnexpectedMessage(Exception):
    pass
class RegisterList:
    @staticmethod
    def insert(*args, **kwargs) -> bool:
        ...
    def __init__(self) -> None:
        ...
    def clear(self) -> None:
        ...
    def empty(self) -> int:
        ...
    def full(self) -> bool:
        ...
    def pop_back(self) -> bool:
        ...
    def push_back(self, arg0: typing.SupportsInt) -> bool:
        ...
    def size(self) -> int:
        ...
class Reset(GenericCommand):
    def __init__(self) -> None:
        ...
class ResponseTimeout(Exception):
    pass
class RestoreFactorySettings(GenericCommand):
    def __init__(self) -> None:
        ...
class Sensor(Sensor_Base):
    class AsciiSubscriberFilterType:
        """
        Members:
        
          StartsWith
        
          DoesNotStartsWith
        """
        DoesNotStartsWith: typing.ClassVar[Sensor.AsciiSubscriberFilterType]  # value = <AsciiSubscriberFilterType.DoesNotStartsWith: 1>
        StartsWith: typing.ClassVar[Sensor.AsciiSubscriberFilterType]  # value = <AsciiSubscriberFilterType.StartsWith: 0>
        __members__: typing.ClassVar[dict[str, Sensor.AsciiSubscriberFilterType]]  # value = {'StartsWith': <AsciiSubscriberFilterType.StartsWith: 0>, 'DoesNotStartsWith': <AsciiSubscriberFilterType.DoesNotStartsWith: 1>}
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
    class BinaryOutputMeasurements:
        class Attitude:
            @typing.overload
            def __init__(self: Registers.System.BinaryOutputMeasurements.Attitude) -> None:
                ...
            @typing.overload
            def __init__(self: Registers.System.BinaryOutputMeasurements.Attitude, arg0: typing.SupportsInt) -> None:
                ...
            @property
            def accelNed(self) -> int:
                ...
            @accelNed.setter
            def accelNed(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def attU(self) -> int:
                ...
            @attU.setter
            def attU(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def dcm(self) -> int:
                ...
            @dcm.setter
            def dcm(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def heave(self) -> int:
                ...
            @heave.setter
            def heave(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def linAccelNed(self) -> int:
                ...
            @linAccelNed.setter
            def linAccelNed(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def linBodyAcc(self) -> int:
                ...
            @linBodyAcc.setter
            def linBodyAcc(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def magNed(self) -> int:
                ...
            @magNed.setter
            def magNed(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def quaternion(self) -> int:
                ...
            @quaternion.setter
            def quaternion(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def ypr(self) -> int:
                ...
            @ypr.setter
            def ypr(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def yprU(self) -> int:
                ...
            @yprU.setter
            def yprU(self, arg1: typing.SupportsInt) -> None:
                ...
        class Common:
            @typing.overload
            def __init__(self: Registers.System.BinaryOutputMeasurements.Common) -> None:
                ...
            @typing.overload
            def __init__(self: Registers.System.BinaryOutputMeasurements.Common, arg0: typing.SupportsInt) -> None:
                ...
            @property
            def accel(self) -> int:
                ...
            @accel.setter
            def accel(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def angularRate(self) -> int:
                ...
            @angularRate.setter
            def angularRate(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def deltas(self) -> int:
                ...
            @deltas.setter
            def deltas(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def imu(self) -> int:
                ...
            @imu.setter
            def imu(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def insStatus(self) -> int:
                ...
            @insStatus.setter
            def insStatus(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def magPres(self) -> int:
                ...
            @magPres.setter
            def magPres(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def posLla(self) -> int:
                ...
            @posLla.setter
            def posLla(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def quaternion(self) -> int:
                ...
            @quaternion.setter
            def quaternion(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def syncInCnt(self) -> int:
                ...
            @syncInCnt.setter
            def syncInCnt(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def timeGps(self) -> int:
                ...
            @timeGps.setter
            def timeGps(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def timeGpsPps(self) -> int:
                ...
            @timeGpsPps.setter
            def timeGpsPps(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def timeStartup(self) -> int:
                ...
            @timeStartup.setter
            def timeStartup(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def timeSyncIn(self) -> int:
                ...
            @timeSyncIn.setter
            def timeSyncIn(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def velNed(self) -> int:
                ...
            @velNed.setter
            def velNed(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def ypr(self) -> int:
                ...
            @ypr.setter
            def ypr(self, arg1: typing.SupportsInt) -> None:
                ...
        class Gnss:
            @typing.overload
            def __init__(self: Registers.System.BinaryOutputMeasurements.Gnss) -> None:
                ...
            @typing.overload
            def __init__(self: Registers.System.BinaryOutputMeasurements.Gnss, arg0: typing.SupportsInt) -> None:
                ...
            @property
            def gnss1AltMsl(self) -> int:
                ...
            @gnss1AltMsl.setter
            def gnss1AltMsl(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss1Dop(self) -> int:
                ...
            @gnss1Dop.setter
            def gnss1Dop(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss1Fix(self) -> int:
                ...
            @gnss1Fix.setter
            def gnss1Fix(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss1NumSats(self) -> int:
                ...
            @gnss1NumSats.setter
            def gnss1NumSats(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss1PosEcef(self) -> int:
                ...
            @gnss1PosEcef.setter
            def gnss1PosEcef(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss1PosLla(self) -> int:
                ...
            @gnss1PosLla.setter
            def gnss1PosLla(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss1PosUncertainty(self) -> int:
                ...
            @gnss1PosUncertainty.setter
            def gnss1PosUncertainty(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss1RawMeas(self) -> int:
                ...
            @gnss1RawMeas.setter
            def gnss1RawMeas(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss1SatInfo(self) -> int:
                ...
            @gnss1SatInfo.setter
            def gnss1SatInfo(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss1Status(self) -> int:
                ...
            @gnss1Status.setter
            def gnss1Status(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss1TimeInfo(self) -> int:
                ...
            @gnss1TimeInfo.setter
            def gnss1TimeInfo(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss1TimeUncertainty(self) -> int:
                ...
            @gnss1TimeUncertainty.setter
            def gnss1TimeUncertainty(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss1TimeUtc(self) -> int:
                ...
            @gnss1TimeUtc.setter
            def gnss1TimeUtc(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss1VelEcef(self) -> int:
                ...
            @gnss1VelEcef.setter
            def gnss1VelEcef(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss1VelNed(self) -> int:
                ...
            @gnss1VelNed.setter
            def gnss1VelNed(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss1VelUncertainty(self) -> int:
                ...
            @gnss1VelUncertainty.setter
            def gnss1VelUncertainty(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gps1Tow(self) -> int:
                ...
            @gps1Tow.setter
            def gps1Tow(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gps1Week(self) -> int:
                ...
            @gps1Week.setter
            def gps1Week(self, arg1: typing.SupportsInt) -> None:
                ...
        class Gnss2:
            @typing.overload
            def __init__(self: Registers.System.BinaryOutputMeasurements.Gnss2) -> None:
                ...
            @typing.overload
            def __init__(self: Registers.System.BinaryOutputMeasurements.Gnss2, arg0: typing.SupportsInt) -> None:
                ...
            @property
            def gnss2AltMsl(self) -> int:
                ...
            @gnss2AltMsl.setter
            def gnss2AltMsl(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss2Dop(self) -> int:
                ...
            @gnss2Dop.setter
            def gnss2Dop(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss2Fix(self) -> int:
                ...
            @gnss2Fix.setter
            def gnss2Fix(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss2NumSats(self) -> int:
                ...
            @gnss2NumSats.setter
            def gnss2NumSats(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss2PosEcef(self) -> int:
                ...
            @gnss2PosEcef.setter
            def gnss2PosEcef(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss2PosLla(self) -> int:
                ...
            @gnss2PosLla.setter
            def gnss2PosLla(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss2PosUncertainty(self) -> int:
                ...
            @gnss2PosUncertainty.setter
            def gnss2PosUncertainty(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss2RawMeas(self) -> int:
                ...
            @gnss2RawMeas.setter
            def gnss2RawMeas(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss2SatInfo(self) -> int:
                ...
            @gnss2SatInfo.setter
            def gnss2SatInfo(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss2Status(self) -> int:
                ...
            @gnss2Status.setter
            def gnss2Status(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss2TimeInfo(self) -> int:
                ...
            @gnss2TimeInfo.setter
            def gnss2TimeInfo(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss2TimeUncertainty(self) -> int:
                ...
            @gnss2TimeUncertainty.setter
            def gnss2TimeUncertainty(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss2TimeUtc(self) -> int:
                ...
            @gnss2TimeUtc.setter
            def gnss2TimeUtc(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss2VelEcef(self) -> int:
                ...
            @gnss2VelEcef.setter
            def gnss2VelEcef(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss2VelNed(self) -> int:
                ...
            @gnss2VelNed.setter
            def gnss2VelNed(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss2VelUncertainty(self) -> int:
                ...
            @gnss2VelUncertainty.setter
            def gnss2VelUncertainty(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gps2Tow(self) -> int:
                ...
            @gps2Tow.setter
            def gps2Tow(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gps2Week(self) -> int:
                ...
            @gps2Week.setter
            def gps2Week(self, arg1: typing.SupportsInt) -> None:
                ...
        class Gnss3:
            @typing.overload
            def __init__(self: Registers.System.BinaryOutputMeasurements.Gnss3) -> None:
                ...
            @typing.overload
            def __init__(self: Registers.System.BinaryOutputMeasurements.Gnss3, arg0: typing.SupportsInt) -> None:
                ...
            @property
            def gnss3AltMsl(self) -> int:
                ...
            @gnss3AltMsl.setter
            def gnss3AltMsl(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss3Dop(self) -> int:
                ...
            @gnss3Dop.setter
            def gnss3Dop(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss3Fix(self) -> int:
                ...
            @gnss3Fix.setter
            def gnss3Fix(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss3NumSats(self) -> int:
                ...
            @gnss3NumSats.setter
            def gnss3NumSats(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss3PosEcef(self) -> int:
                ...
            @gnss3PosEcef.setter
            def gnss3PosEcef(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss3PosLla(self) -> int:
                ...
            @gnss3PosLla.setter
            def gnss3PosLla(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss3PosUncertainty(self) -> int:
                ...
            @gnss3PosUncertainty.setter
            def gnss3PosUncertainty(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss3RawMeas(self) -> int:
                ...
            @gnss3RawMeas.setter
            def gnss3RawMeas(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss3SatInfo(self) -> int:
                ...
            @gnss3SatInfo.setter
            def gnss3SatInfo(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss3Status(self) -> int:
                ...
            @gnss3Status.setter
            def gnss3Status(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss3TimeInfo(self) -> int:
                ...
            @gnss3TimeInfo.setter
            def gnss3TimeInfo(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss3TimeUncertainty(self) -> int:
                ...
            @gnss3TimeUncertainty.setter
            def gnss3TimeUncertainty(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss3TimeUtc(self) -> int:
                ...
            @gnss3TimeUtc.setter
            def gnss3TimeUtc(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss3VelEcef(self) -> int:
                ...
            @gnss3VelEcef.setter
            def gnss3VelEcef(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss3VelNed(self) -> int:
                ...
            @gnss3VelNed.setter
            def gnss3VelNed(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gnss3VelUncertainty(self) -> int:
                ...
            @gnss3VelUncertainty.setter
            def gnss3VelUncertainty(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gps3Tow(self) -> int:
                ...
            @gps3Tow.setter
            def gps3Tow(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def gps3Week(self) -> int:
                ...
            @gps3Week.setter
            def gps3Week(self, arg1: typing.SupportsInt) -> None:
                ...
        class Imu:
            @typing.overload
            def __init__(self: Registers.System.BinaryOutputMeasurements.Imu) -> None:
                ...
            @typing.overload
            def __init__(self: Registers.System.BinaryOutputMeasurements.Imu, arg0: typing.SupportsInt) -> None:
                ...
            @property
            def accel(self) -> int:
                ...
            @accel.setter
            def accel(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def angularRate(self) -> int:
                ...
            @angularRate.setter
            def angularRate(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def deltaTheta(self) -> int:
                ...
            @deltaTheta.setter
            def deltaTheta(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def deltaVel(self) -> int:
                ...
            @deltaVel.setter
            def deltaVel(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def imuStatus(self) -> int:
                ...
            @imuStatus.setter
            def imuStatus(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def mag(self) -> int:
                ...
            @mag.setter
            def mag(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def pressure(self) -> int:
                ...
            @pressure.setter
            def pressure(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def sensSat(self) -> int:
                ...
            @sensSat.setter
            def sensSat(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def temperature(self) -> int:
                ...
            @temperature.setter
            def temperature(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def uncompAccel(self) -> int:
                ...
            @uncompAccel.setter
            def uncompAccel(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def uncompGyro(self) -> int:
                ...
            @uncompGyro.setter
            def uncompGyro(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def uncompMag(self) -> int:
                ...
            @uncompMag.setter
            def uncompMag(self, arg1: typing.SupportsInt) -> None:
                ...
        class Ins:
            @typing.overload
            def __init__(self: Registers.System.BinaryOutputMeasurements.Ins) -> None:
                ...
            @typing.overload
            def __init__(self: Registers.System.BinaryOutputMeasurements.Ins, arg0: typing.SupportsInt) -> None:
                ...
            @property
            def accelEcef(self) -> int:
                ...
            @accelEcef.setter
            def accelEcef(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def insStatus(self) -> int:
                ...
            @insStatus.setter
            def insStatus(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def linAccelEcef(self) -> int:
                ...
            @linAccelEcef.setter
            def linAccelEcef(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def magEcef(self) -> int:
                ...
            @magEcef.setter
            def magEcef(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def posEcef(self) -> int:
                ...
            @posEcef.setter
            def posEcef(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def posLla(self) -> int:
                ...
            @posLla.setter
            def posLla(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def posU(self) -> int:
                ...
            @posU.setter
            def posU(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def velBody(self) -> int:
                ...
            @velBody.setter
            def velBody(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def velEcef(self) -> int:
                ...
            @velEcef.setter
            def velEcef(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def velNed(self) -> int:
                ...
            @velNed.setter
            def velNed(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def velU(self) -> int:
                ...
            @velU.setter
            def velU(self, arg1: typing.SupportsInt) -> None:
                ...
        class Time:
            @typing.overload
            def __init__(self: Registers.System.BinaryOutputMeasurements.Time) -> None:
                ...
            @typing.overload
            def __init__(self: Registers.System.BinaryOutputMeasurements.Time, arg0: typing.SupportsInt) -> None:
                ...
            @property
            def syncInCnt(self) -> int:
                ...
            @syncInCnt.setter
            def syncInCnt(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def syncOutCnt(self) -> int:
                ...
            @syncOutCnt.setter
            def syncOutCnt(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def timeGps(self) -> int:
                ...
            @timeGps.setter
            def timeGps(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def timeGpsPps(self) -> int:
                ...
            @timeGpsPps.setter
            def timeGpsPps(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def timeGpsTow(self) -> int:
                ...
            @timeGpsTow.setter
            def timeGpsTow(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def timeGpsWeek(self) -> int:
                ...
            @timeGpsWeek.setter
            def timeGpsWeek(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def timeStartup(self) -> int:
                ...
            @timeStartup.setter
            def timeStartup(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def timeStatus(self) -> int:
                ...
            @timeStatus.setter
            def timeStatus(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def timeSyncIn(self) -> int:
                ...
            @timeSyncIn.setter
            def timeSyncIn(self, arg1: typing.SupportsInt) -> None:
                ...
            @property
            def timeUtc(self) -> int:
                ...
            @timeUtc.setter
            def timeUtc(self, arg1: typing.SupportsInt) -> None:
                ...
        attitude: ...
        common: ...
        gnss: ...
        gnss2: ...
        gnss3: ...
        imu: ...
        ins: ...
        time: ...
        def __init__(self: Registers.System.BinaryOutputMeasurements) -> None:
            ...
        def toHeaderBytes(self: Registers.System.BinaryOutputMeasurements) -> bytes:
            ...
    class FaSubscriberFilterType:
        """
        Members:
        
          ExactMatch
        
          AnyMatch
        
          NotExactMatch
        """
        AnyMatch: typing.ClassVar[Sensor.FaSubscriberFilterType]  # value = <FaSubscriberFilterType.AnyMatch: 1>
        ExactMatch: typing.ClassVar[Sensor.FaSubscriberFilterType]  # value = <FaSubscriberFilterType.ExactMatch: 0>
        NotExactMatch: typing.ClassVar[Sensor.FaSubscriberFilterType]  # value = <FaSubscriberFilterType.NotExactMatch: 2>
        __members__: typing.ClassVar[dict[str, Sensor.FaSubscriberFilterType]]  # value = {'ExactMatch': <FaSubscriberFilterType.ExactMatch: 0>, 'AnyMatch': <FaSubscriberFilterType.AnyMatch: 1>, 'NotExactMatch': <FaSubscriberFilterType.NotExactMatch: 2>}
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
    class Fb00SubscriberFilter:
        completedFaMessage: bool
        packet: bool
        @typing.overload
        def __init__(self) -> None:
            ...
        @typing.overload
        def __init__(self, arg0: bool, arg1: bool) -> None:
            ...
    class MeasQueueMode:
        """
        Members:
        
          Off
        
          Force
        
          Try
        
          Retry
        """
        Force: typing.ClassVar[Sensor.MeasQueueMode]  # value = <MeasQueueMode.Force: 1>
        Off: typing.ClassVar[Sensor.MeasQueueMode]  # value = <MeasQueueMode.Off: 0>
        Retry: typing.ClassVar[Sensor.MeasQueueMode]  # value = <MeasQueueMode.Retry: 3>
        Try: typing.ClassVar[Sensor.MeasQueueMode]  # value = <MeasQueueMode.Try: 2>
        __members__: typing.ClassVar[dict[str, Sensor.MeasQueueMode]]  # value = {'Off': <MeasQueueMode.Off: 0>, 'Force': <MeasQueueMode.Force: 1>, 'Try': <MeasQueueMode.Try: 2>, 'Retry': <MeasQueueMode.Retry: 3>}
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
    class SendCommandBlockMode:
        """
        Members:
        
          none
        
          Block
        
          BlockWithRetry
        """
        Block: typing.ClassVar[Sensor.SendCommandBlockMode]  # value = <SendCommandBlockMode.Block: 1>
        BlockWithRetry: typing.ClassVar[Sensor.SendCommandBlockMode]  # value = <SendCommandBlockMode.BlockWithRetry: 2>
        __members__: typing.ClassVar[dict[str, Sensor.SendCommandBlockMode]]  # value = {'none': <SendCommandBlockMode.none: 0>, 'Block': <SendCommandBlockMode.Block: 1>, 'BlockWithRetry': <SendCommandBlockMode.BlockWithRetry: 2>}
        none: typing.ClassVar[Sensor.SendCommandBlockMode]  # value = <SendCommandBlockMode.none: 0>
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
    class SerialPort:
        """
        Members:
        
          ActiveSerial
        
          Serial1
        
          Serial2
        
          Poll
        """
        ActiveSerial: typing.ClassVar[Sensor.SerialPort]  # value = <SerialPort.ActiveSerial: 0>
        Poll: typing.ClassVar[Sensor.SerialPort]  # value = <SerialPort.Poll: 63>
        Serial1: typing.ClassVar[Sensor.SerialPort]  # value = <SerialPort.Serial1: 1>
        Serial2: typing.ClassVar[Sensor.SerialPort]  # value = <SerialPort.Serial2: 2>
        __members__: typing.ClassVar[dict[str, Sensor.SerialPort]]  # value = {'ActiveSerial': <SerialPort.ActiveSerial: 0>, 'Serial1': <SerialPort.Serial1: 1>, 'Serial2': <SerialPort.Serial2: 2>, 'Poll': <SerialPort.Poll: 63>}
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
    class SyncByte:
        """
        Members:
        
          Ascii
        
          FA
        
          FB
        
          none
        """
        Ascii: typing.ClassVar[PacketDetails.SyncByte]  # value = <SyncByte.Ascii: 36>
        FA: typing.ClassVar[PacketDetails.SyncByte]  # value = <SyncByte.FA: 250>
        FB: typing.ClassVar[PacketDetails.SyncByte]  # value = <SyncByte.FB: 251>
        __members__: typing.ClassVar[dict[str, PacketDetails.SyncByte]]  # value = {'Ascii': <SyncByte.Ascii: 36>, 'FA': <SyncByte.FA: 250>, 'FB': <SyncByte.FB: 251>, 'none': <SyncByte.none: 0>}
        none: typing.ClassVar[PacketDetails.SyncByte]  # value = <SyncByte.none: 0>
        def __eq__(self, other: typing.Any) -> bool:
            ...
        def __getstate__(self) -> int:
            ...
        def __hash__(self) -> int:
            ...
        def __index__(self: PacketDetails.SyncByte) -> int:
            ...
        def __init__(self: PacketDetails.SyncByte, value: typing.SupportsInt) -> None:
            ...
        def __int__(self: PacketDetails.SyncByte) -> int:
            ...
        def __ne__(self, other: typing.Any) -> bool:
            ...
        def __repr__(self) -> str:
            ...
        def __setstate__(self: PacketDetails.SyncByte, state: typing.SupportsInt) -> None:
            ...
        def __str__(self) -> str:
            ...
        @property
        def name(self) -> str:
            ...
        @property
        def value(self) -> int:
            ...
    BaudRate = Registers.System.BaudRate.BaudRates
    @typing.overload
    def __init__(self, mode: Sensor.MeasQueueMode = ...) -> None:
        ...
    @typing.overload
    def __init__(self, mainBuffer: ByteBuffer, fbBuffer: ByteBuffer, mode: Sensor.MeasQueueMode = ...) -> None:
        ...
    def autoConnect(self, portName: PortName, monitorAsyncErrors: bool = False) -> None:
        ...
    @typing.overload
    def connect(self, portName: PortName, baudRate: Registers.System.BaudRate.BaudRates, monitorAsyncErrors: bool = False) -> None:
        ...
    @typing.overload
    def connect(self, arg0: ...) -> None:
        ...
    def disconnect(self) -> None:
        ...
    def reset(self) -> None:
        ...
class Sensor_Base:
    def __enter__(self) -> Sensor_Base:
        ...
    def __exit__(self, arg0: type | None, arg1: typing.Any | None, arg2: typing.Any | None) -> None:
        ...
    def asyncErrorQueueSize(self) -> int:
        ...
    def asyncOutputEnable(self, arg0: AsyncOutputEnable.State) -> None:
        ...
    @typing.overload
    def changeBaudRate(self, arg0: Registers.System.BaudRate.BaudRates) -> None:
        ...
    @typing.overload
    def changeBaudRate(self, arg0: Registers.System.BaudRate.BaudRates, arg1: Registers.System.BaudRate.SerialPort) -> None:
        ...
    def changeHostBaudRate(self, arg0: Registers.System.BaudRate.BaudRates) -> None:
        ...
    def clearAsyncErrorQueue(self) -> None:
        ...
    def connectedBaudRate(self) -> vectornav.Registers.System.BaudRate.BaudRates | None:
        ...
    def connectedPortName(self) -> vectornav.PortName | None:
        ...
    def deregisterReceivedByteBuffer(self) -> None:
        ...
    def disconnect(self) -> None:
        ...
    @typing.overload
    def getMostRecentMeasurement(self) -> vectornav.CompositeData | None:
        ...
    @typing.overload
    def getMostRecentMeasurement(self, arg0: bool) -> vectornav.CompositeData | None:
        ...
    @typing.overload
    def getNextMeasurement(self) -> vectornav.CompositeData | None:
        ...
    @typing.overload
    def getNextMeasurement(self, arg0: bool) -> vectornav.CompositeData | None:
        ...
    def hasMeasurement(self) -> bool:
        ...
    def knownAccelerationDisturbance(self, arg0: KnownAccelerationDisturbance.State) -> None:
        ...
    def knownMagneticDisturbance(self, arg0: KnownMagneticDisturbance.State) -> None:
        ...
    @typing.overload
    def readRegister(self, arg0: Registers.Register, arg1: bool) -> None:
        ...
    @typing.overload
    def readRegister(self, arg0: Registers.Register) -> None:
        ...
    def registerReceivedByteBuffer(self, arg0: ByteBuffer) -> None:
        ...
    def restoreFactorySettings(self) -> None:
        ...
    @typing.overload
    def sendCommand(self, arg0: GenericCommand, arg1: ..., arg2: datetime.timedelta, arg3: datetime.timedelta) -> None:
        ...
    @typing.overload
    def sendCommand(self, arg0: GenericCommand, arg1: ..., arg2: datetime.timedelta) -> None:
        ...
    @typing.overload
    def sendCommand(self, arg0: GenericCommand, arg1: ...) -> None:
        ...
    @typing.overload
    def serialSend(self, arg0: str, arg1: typing.SupportsInt) -> None:
        ...
    @typing.overload
    def serialSend(self, arg0: str) -> None:
        ...
    def setFilterBias(self) -> None:
        ...
    @typing.overload
    def setInitialHeading(self, arg0: typing.SupportsFloat) -> None:
        ...
    @typing.overload
    def setInitialHeading(self, arg0: VnTypes.Ypr) -> None:
        ...
    @typing.overload
    def setInitialHeading(self, arg0: VnTypes.Quat) -> None:
        ...
    @typing.overload
    def subscribeToMessage(self, arg0: PacketQueue_Interface, arg1: PacketDetails.SyncByte) -> None:
        ...
    @typing.overload
    def subscribeToMessage(self, arg0: PacketQueue_Interface, arg1: Registers.System.BinaryOutputMeasurements, arg2: ...) -> None:
        ...
    @typing.overload
    def subscribeToMessage(self, arg0: PacketQueue_Interface, arg1: AsciiHeader, arg2: ...) -> None:
        ...
    @typing.overload
    def subscribeToMessage(self, arg0: PacketQueue_Interface, arg1: ...) -> None:
        ...
    def throwIfAsyncError(self) -> None:
        ...
    @typing.overload
    def unsubscribeFromMessage(self, arg0: PacketQueue_Interface, arg1: Registers.System.BinaryOutputMeasurements) -> None:
        ...
    @typing.overload
    def unsubscribeFromMessage(self, arg0: PacketQueue_Interface, arg1: AsciiHeader) -> None:
        ...
    @typing.overload
    def unsubscribeFromMessage(self, arg0: PacketQueue_Interface, arg1: PacketDetails.SyncByte) -> None:
        ...
    def verifySensorConnectivity(self) -> bool:
        ...
    @typing.overload
    def writeRegister(self, arg0: Registers.ConfigurationRegister, arg1: bool) -> None:
        ...
    @typing.overload
    def writeRegister(self, arg0: Registers.ConfigurationRegister) -> None:
        ...
    def writeSettings(self) -> None:
        ...
class SerialBufferOverflow(Exception):
    pass
class SerialPortClosed(Exception):
    pass
class SerialReadFailed(Exception):
    pass
class SerialWriteFailed(Exception):
    pass
class SetFilterBias(GenericCommand):
    def __init__(self) -> None:
        ...
class SetInitialHeading(GenericCommand):
    def __init__(self, arg0: typing.SupportsFloat) -> None:
        ...
class TooManyParameters(Exception):
    pass
class UnauthorizedAccess(Exception):
    pass
class UnexpectedSerialError(Exception):
    pass
class UnsupportedBaudRate(Exception):
    pass
class WatchdogReset(Exception):
    pass
class WriteSettings(GenericCommand):
    def __init__(self) -> None:
        ...
def calculateCRC(arg0: bytes) -> int:
    """
    Calculates 16-bit CRC from byte buffer
    """
def calculateChecksum(arg0: bytes) -> int:
    """
    Calculates 8-bit checksum from byte buffer
    """
def frameVnAsciiString(arg0: str) -> str:
    """
    Frames an ASCII command string according to VN protocol
    """
def now() -> datetime.timedelta:
    ...
