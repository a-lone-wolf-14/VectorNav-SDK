"""
System Submodule
"""
from __future__ import annotations
import typing
import vectornav.Registers
__all__: list[str] = ['AsyncOutputFreq', 'AsyncOutputType', 'BaudRate', 'BinaryOutput', 'BinaryOutput1', 'BinaryOutput2', 'BinaryOutput3', 'BinaryOutputMeasurements', 'FwVer', 'HwVer', 'LegacyCompatibilitySettings', 'Model', 'NmeaOutput1', 'NmeaOutput2', 'ProtocolControl', 'Serial', 'SyncControl', 'SyncStatus', 'UserTag']
class AsyncOutputFreq(vectornav.Registers.ConfigurationRegister):
    class Adof:
        """
        Members:
        
          Rate0Hz
        
          Rate1Hz
        
          Rate2Hz
        
          Rate4Hz
        
          Rate5Hz
        
          Rate10Hz
        
          Rate20Hz
        
          Rate25Hz
        
          Rate40Hz
        
          Rate50Hz
        
          Rate100Hz
        
          Rate200Hz
        """
        Rate0Hz: typing.ClassVar[AsyncOutputFreq.Adof]  # value = <Adof.Rate0Hz: 0>
        Rate100Hz: typing.ClassVar[AsyncOutputFreq.Adof]  # value = <Adof.Rate100Hz: 100>
        Rate10Hz: typing.ClassVar[AsyncOutputFreq.Adof]  # value = <Adof.Rate10Hz: 10>
        Rate1Hz: typing.ClassVar[AsyncOutputFreq.Adof]  # value = <Adof.Rate1Hz: 1>
        Rate200Hz: typing.ClassVar[AsyncOutputFreq.Adof]  # value = <Adof.Rate200Hz: 200>
        Rate20Hz: typing.ClassVar[AsyncOutputFreq.Adof]  # value = <Adof.Rate20Hz: 20>
        Rate25Hz: typing.ClassVar[AsyncOutputFreq.Adof]  # value = <Adof.Rate25Hz: 25>
        Rate2Hz: typing.ClassVar[AsyncOutputFreq.Adof]  # value = <Adof.Rate2Hz: 2>
        Rate40Hz: typing.ClassVar[AsyncOutputFreq.Adof]  # value = <Adof.Rate40Hz: 40>
        Rate4Hz: typing.ClassVar[AsyncOutputFreq.Adof]  # value = <Adof.Rate4Hz: 4>
        Rate50Hz: typing.ClassVar[AsyncOutputFreq.Adof]  # value = <Adof.Rate50Hz: 50>
        Rate5Hz: typing.ClassVar[AsyncOutputFreq.Adof]  # value = <Adof.Rate5Hz: 5>
        __members__: typing.ClassVar[dict[str, AsyncOutputFreq.Adof]]  # value = {'Rate0Hz': <Adof.Rate0Hz: 0>, 'Rate1Hz': <Adof.Rate1Hz: 1>, 'Rate2Hz': <Adof.Rate2Hz: 2>, 'Rate4Hz': <Adof.Rate4Hz: 4>, 'Rate5Hz': <Adof.Rate5Hz: 5>, 'Rate10Hz': <Adof.Rate10Hz: 10>, 'Rate20Hz': <Adof.Rate20Hz: 20>, 'Rate25Hz': <Adof.Rate25Hz: 25>, 'Rate40Hz': <Adof.Rate40Hz: 40>, 'Rate50Hz': <Adof.Rate50Hz: 50>, 'Rate100Hz': <Adof.Rate100Hz: 100>, 'Rate200Hz': <Adof.Rate200Hz: 200>}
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
        ActiveSerial: typing.ClassVar[AsyncOutputFreq.SerialPort]  # value = <SerialPort.ActiveSerial: 0>
        Poll: typing.ClassVar[AsyncOutputFreq.SerialPort]  # value = <SerialPort.Poll: 63>
        Serial1: typing.ClassVar[AsyncOutputFreq.SerialPort]  # value = <SerialPort.Serial1: 1>
        Serial2: typing.ClassVar[AsyncOutputFreq.SerialPort]  # value = <SerialPort.Serial2: 2>
        __members__: typing.ClassVar[dict[str, AsyncOutputFreq.SerialPort]]  # value = {'ActiveSerial': <SerialPort.ActiveSerial: 0>, 'Serial1': <SerialPort.Serial1: 1>, 'Serial2': <SerialPort.Serial2: 2>, 'Poll': <SerialPort.Poll: 63>}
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
    adof: ... | None
    serialPort: ...
    def __init__(self) -> None:
        ...
class AsyncOutputType(vectornav.Registers.ConfigurationRegister):
    class Ador:
        """
        Members:
        
          OFF
        
          YPR
        
          QTN
        
          QMR
        
          MAG
        
          ACC
        
          GYR
        
          MAR
        
          YMR
        
          YBA
        
          YIA
        
          IMU
        
          GPS
        
          GPE
        
          INS
        
          INE
        
          ISL
        
          ISE
        
          DTV
        
          G2S
        
          G2E
        
          HVE
        """
        ACC: typing.ClassVar[AsyncOutputType.Ador]  # value = <Ador.ACC: 11>
        DTV: typing.ClassVar[AsyncOutputType.Ador]  # value = <Ador.DTV: 30>
        G2E: typing.ClassVar[AsyncOutputType.Ador]  # value = <Ador.G2E: 33>
        G2S: typing.ClassVar[AsyncOutputType.Ador]  # value = <Ador.G2S: 32>
        GPE: typing.ClassVar[AsyncOutputType.Ador]  # value = <Ador.GPE: 21>
        GPS: typing.ClassVar[AsyncOutputType.Ador]  # value = <Ador.GPS: 20>
        GYR: typing.ClassVar[AsyncOutputType.Ador]  # value = <Ador.GYR: 12>
        HVE: typing.ClassVar[AsyncOutputType.Ador]  # value = <Ador.HVE: 34>
        IMU: typing.ClassVar[AsyncOutputType.Ador]  # value = <Ador.IMU: 19>
        INE: typing.ClassVar[AsyncOutputType.Ador]  # value = <Ador.INE: 23>
        INS: typing.ClassVar[AsyncOutputType.Ador]  # value = <Ador.INS: 22>
        ISE: typing.ClassVar[AsyncOutputType.Ador]  # value = <Ador.ISE: 29>
        ISL: typing.ClassVar[AsyncOutputType.Ador]  # value = <Ador.ISL: 28>
        MAG: typing.ClassVar[AsyncOutputType.Ador]  # value = <Ador.MAG: 10>
        MAR: typing.ClassVar[AsyncOutputType.Ador]  # value = <Ador.MAR: 13>
        OFF: typing.ClassVar[AsyncOutputType.Ador]  # value = <Ador.OFF: 0>
        QMR: typing.ClassVar[AsyncOutputType.Ador]  # value = <Ador.QMR: 8>
        QTN: typing.ClassVar[AsyncOutputType.Ador]  # value = <Ador.QTN: 2>
        YBA: typing.ClassVar[AsyncOutputType.Ador]  # value = <Ador.YBA: 16>
        YIA: typing.ClassVar[AsyncOutputType.Ador]  # value = <Ador.YIA: 17>
        YMR: typing.ClassVar[AsyncOutputType.Ador]  # value = <Ador.YMR: 14>
        YPR: typing.ClassVar[AsyncOutputType.Ador]  # value = <Ador.YPR: 1>
        __members__: typing.ClassVar[dict[str, AsyncOutputType.Ador]]  # value = {'OFF': <Ador.OFF: 0>, 'YPR': <Ador.YPR: 1>, 'QTN': <Ador.QTN: 2>, 'QMR': <Ador.QMR: 8>, 'MAG': <Ador.MAG: 10>, 'ACC': <Ador.ACC: 11>, 'GYR': <Ador.GYR: 12>, 'MAR': <Ador.MAR: 13>, 'YMR': <Ador.YMR: 14>, 'YBA': <Ador.YBA: 16>, 'YIA': <Ador.YIA: 17>, 'IMU': <Ador.IMU: 19>, 'GPS': <Ador.GPS: 20>, 'GPE': <Ador.GPE: 21>, 'INS': <Ador.INS: 22>, 'INE': <Ador.INE: 23>, 'ISL': <Ador.ISL: 28>, 'ISE': <Ador.ISE: 29>, 'DTV': <Ador.DTV: 30>, 'G2S': <Ador.G2S: 32>, 'G2E': <Ador.G2E: 33>, 'HVE': <Ador.HVE: 34>}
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
        ActiveSerial: typing.ClassVar[AsyncOutputType.SerialPort]  # value = <SerialPort.ActiveSerial: 0>
        Poll: typing.ClassVar[AsyncOutputType.SerialPort]  # value = <SerialPort.Poll: 63>
        Serial1: typing.ClassVar[AsyncOutputType.SerialPort]  # value = <SerialPort.Serial1: 1>
        Serial2: typing.ClassVar[AsyncOutputType.SerialPort]  # value = <SerialPort.Serial2: 2>
        __members__: typing.ClassVar[dict[str, AsyncOutputType.SerialPort]]  # value = {'ActiveSerial': <SerialPort.ActiveSerial: 0>, 'Serial1': <SerialPort.Serial1: 1>, 'Serial2': <SerialPort.Serial2: 2>, 'Poll': <SerialPort.Poll: 63>}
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
    ador: ... | None
    serialPort: ...
    def __init__(self) -> None:
        ...
class BaudRate(vectornav.Registers.ConfigurationRegister):
    class BaudRates:
        """
        Members:
        
          Baud9600
        
          Baud19200
        
          Baud38400
        
          Baud57600
        
          Baud115200
        
          Baud128000
        
          Baud230400
        
          Baud460800
        
          Baud921600
        """
        Baud115200: typing.ClassVar[BaudRate.BaudRates]  # value = <BaudRates.Baud115200: 115200>
        Baud128000: typing.ClassVar[BaudRate.BaudRates]  # value = <BaudRates.Baud128000: 128000>
        Baud19200: typing.ClassVar[BaudRate.BaudRates]  # value = <BaudRates.Baud19200: 19200>
        Baud230400: typing.ClassVar[BaudRate.BaudRates]  # value = <BaudRates.Baud230400: 230400>
        Baud38400: typing.ClassVar[BaudRate.BaudRates]  # value = <BaudRates.Baud38400: 38400>
        Baud460800: typing.ClassVar[BaudRate.BaudRates]  # value = <BaudRates.Baud460800: 460800>
        Baud57600: typing.ClassVar[BaudRate.BaudRates]  # value = <BaudRates.Baud57600: 57600>
        Baud921600: typing.ClassVar[BaudRate.BaudRates]  # value = <BaudRates.Baud921600: 921600>
        Baud9600: typing.ClassVar[BaudRate.BaudRates]  # value = <BaudRates.Baud9600: 9600>
        __members__: typing.ClassVar[dict[str, BaudRate.BaudRates]]  # value = {'Baud9600': <BaudRates.Baud9600: 9600>, 'Baud19200': <BaudRates.Baud19200: 19200>, 'Baud38400': <BaudRates.Baud38400: 38400>, 'Baud57600': <BaudRates.Baud57600: 57600>, 'Baud115200': <BaudRates.Baud115200: 115200>, 'Baud128000': <BaudRates.Baud128000: 128000>, 'Baud230400': <BaudRates.Baud230400: 230400>, 'Baud460800': <BaudRates.Baud460800: 460800>, 'Baud921600': <BaudRates.Baud921600: 921600>}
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
        ActiveSerial: typing.ClassVar[BaudRate.SerialPort]  # value = <SerialPort.ActiveSerial: 0>
        Poll: typing.ClassVar[BaudRate.SerialPort]  # value = <SerialPort.Poll: 63>
        Serial1: typing.ClassVar[BaudRate.SerialPort]  # value = <SerialPort.Serial1: 1>
        Serial2: typing.ClassVar[BaudRate.SerialPort]  # value = <SerialPort.Serial2: 2>
        __members__: typing.ClassVar[dict[str, BaudRate.SerialPort]]  # value = {'ActiveSerial': <SerialPort.ActiveSerial: 0>, 'Serial1': <SerialPort.Serial1: 1>, 'Serial2': <SerialPort.Serial2: 2>, 'Poll': <SerialPort.Poll: 63>}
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
    baudRate: ... | None
    serialPort: ...
    def __init__(self) -> None:
        ...
class BinaryOutput(vectornav.Registers.ConfigurationRegister, BinaryOutputMeasurements):
    class AsyncMode:
        @typing.overload
        def __init__(self) -> None:
            ...
        @typing.overload
        def __init__(self, arg0: typing.SupportsInt) -> None:
            ...
        @property
        def serial1(self) -> int:
            ...
        @serial1.setter
        def serial1(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def serial2(self) -> int:
            ...
        @serial2.setter
        def serial2(self, arg1: typing.SupportsInt) -> None:
            ...
    asyncMode: ...
    @property
    def rateDivisor(self) -> int | None:
        ...
    @rateDivisor.setter
    def rateDivisor(self, arg0: typing.SupportsInt | None) -> None:
        ...
class BinaryOutput1(BinaryOutput):
    def __init__(self) -> None:
        ...
class BinaryOutput2(BinaryOutput):
    def __init__(self) -> None:
        ...
class BinaryOutput3(BinaryOutput):
    def __init__(self) -> None:
        ...
class BinaryOutputMeasurements:
    class Attitude:
        @typing.overload
        def __init__(self) -> None:
            ...
        @typing.overload
        def __init__(self, arg0: typing.SupportsInt) -> None:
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
        def __init__(self) -> None:
            ...
        @typing.overload
        def __init__(self, arg0: typing.SupportsInt) -> None:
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
        def __init__(self) -> None:
            ...
        @typing.overload
        def __init__(self, arg0: typing.SupportsInt) -> None:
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
        def __init__(self) -> None:
            ...
        @typing.overload
        def __init__(self, arg0: typing.SupportsInt) -> None:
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
        def __init__(self) -> None:
            ...
        @typing.overload
        def __init__(self, arg0: typing.SupportsInt) -> None:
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
        def __init__(self) -> None:
            ...
        @typing.overload
        def __init__(self, arg0: typing.SupportsInt) -> None:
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
        def __init__(self) -> None:
            ...
        @typing.overload
        def __init__(self, arg0: typing.SupportsInt) -> None:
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
        def __init__(self) -> None:
            ...
        @typing.overload
        def __init__(self, arg0: typing.SupportsInt) -> None:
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
    def __init__(self) -> None:
        ...
    def toHeaderBytes(self) -> bytes:
        ...
class FwVer(vectornav.Registers.MeasurementRegister):
    fwVer: ...
    def __init__(self) -> None:
        ...
class HwVer(vectornav.Registers.MeasurementRegister):
    def __init__(self) -> None:
        ...
    @property
    def hwMinVer(self) -> int:
        ...
    @hwMinVer.setter
    def hwMinVer(self, arg0: typing.SupportsInt) -> None:
        ...
    @property
    def hwVer(self) -> int:
        ...
    @hwVer.setter
    def hwVer(self, arg0: typing.SupportsInt) -> None:
        ...
class LegacyCompatibilitySettings(vectornav.Registers.ConfigurationRegister):
    class GnssLegacy:
        @typing.overload
        def __init__(self) -> None:
            ...
        @typing.overload
        def __init__(self, arg0: typing.SupportsInt) -> None:
            ...
        @property
        def alwaysPpsPulse(self) -> int:
            ...
        @alwaysPpsPulse.setter
        def alwaysPpsPulse(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def legacyGnssFix(self) -> int:
            ...
        @legacyGnssFix.setter
        def legacyGnssFix(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def requireReg55Reset(self) -> int:
            ...
        @requireReg55Reset.setter
        def requireReg55Reset(self, arg1: typing.SupportsInt) -> None:
            ...
    class HwLegacy:
        """
        Members:
        
          Current
        
          Legacy
        """
        Current: typing.ClassVar[LegacyCompatibilitySettings.HwLegacy]  # value = <HwLegacy.Current: 0>
        Legacy: typing.ClassVar[LegacyCompatibilitySettings.HwLegacy]  # value = <HwLegacy.Legacy: 1>
        __members__: typing.ClassVar[dict[str, LegacyCompatibilitySettings.HwLegacy]]  # value = {'Current': <HwLegacy.Current: 0>, 'Legacy': <HwLegacy.Legacy: 1>}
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
    class ImuLegacy:
        """
        Members:
        
          Current
        
          Legacy
        """
        Current: typing.ClassVar[LegacyCompatibilitySettings.ImuLegacy]  # value = <ImuLegacy.Current: 0>
        Legacy: typing.ClassVar[LegacyCompatibilitySettings.ImuLegacy]  # value = <ImuLegacy.Legacy: 1>
        __members__: typing.ClassVar[dict[str, LegacyCompatibilitySettings.ImuLegacy]]  # value = {'Current': <ImuLegacy.Current: 0>, 'Legacy': <ImuLegacy.Legacy: 1>}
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
    class InsLegacy:
        """
        Members:
        
          Current
        
          Legacy
        """
        Current: typing.ClassVar[LegacyCompatibilitySettings.InsLegacy]  # value = <InsLegacy.Current: 0>
        Legacy: typing.ClassVar[LegacyCompatibilitySettings.InsLegacy]  # value = <InsLegacy.Legacy: 1>
        __members__: typing.ClassVar[dict[str, LegacyCompatibilitySettings.InsLegacy]]  # value = {'Current': <InsLegacy.Current: 0>, 'Legacy': <InsLegacy.Legacy: 1>}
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
    gnssLegacy: ...
    hwLegacy: ... | None
    imuLegacy: ... | None
    insLegacy: ... | None
    def __init__(self) -> None:
        ...
class Model(vectornav.Registers.MeasurementRegister):
    model: ...
    def __init__(self) -> None:
        ...
class NmeaOutput1(vectornav.Registers.ConfigurationRegister):
    class GnssSelect:
        """
        Members:
        
          GnssA
        
          ActiveReceiver
        """
        ActiveReceiver: typing.ClassVar[NmeaOutput1.GnssSelect]  # value = <GnssSelect.ActiveReceiver: 1>
        GnssA: typing.ClassVar[NmeaOutput1.GnssSelect]  # value = <GnssSelect.GnssA: 0>
        __members__: typing.ClassVar[dict[str, NmeaOutput1.GnssSelect]]  # value = {'GnssA': <GnssSelect.GnssA: 0>, 'ActiveReceiver': <GnssSelect.ActiveReceiver: 1>}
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
    class Mode:
        """
        Members:
        
          V41GPID
        
          V23GPID
        
          V41SYSID
        """
        V23GPID: typing.ClassVar[NmeaOutput1.Mode]  # value = <Mode.V23GPID: 1>
        V41GPID: typing.ClassVar[NmeaOutput1.Mode]  # value = <Mode.V41GPID: 0>
        V41SYSID: typing.ClassVar[NmeaOutput1.Mode]  # value = <Mode.V41SYSID: 2>
        __members__: typing.ClassVar[dict[str, NmeaOutput1.Mode]]  # value = {'V41GPID': <Mode.V41GPID: 0>, 'V23GPID': <Mode.V23GPID: 1>, 'V41SYSID': <Mode.V41SYSID: 2>}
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
    class MsgSelection:
        @typing.overload
        def __init__(self) -> None:
            ...
        @typing.overload
        def __init__(self, arg0: typing.SupportsInt) -> None:
            ...
        @property
        def ggaGnss(self) -> int:
            ...
        @ggaGnss.setter
        def ggaGnss(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def ggaIns(self) -> int:
            ...
        @ggaIns.setter
        def ggaIns(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def gllGnss(self) -> int:
            ...
        @gllGnss.setter
        def gllGnss(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def gllIns(self) -> int:
            ...
        @gllIns.setter
        def gllIns(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def gsaGnss(self) -> int:
            ...
        @gsaGnss.setter
        def gsaGnss(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def gsvGnss(self) -> int:
            ...
        @gsvGnss.setter
        def gsvGnss(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def hdgIns(self) -> int:
            ...
        @hdgIns.setter
        def hdgIns(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def hdtIns(self) -> int:
            ...
        @hdtIns.setter
        def hdtIns(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def indyn(self) -> int:
            ...
        @indyn.setter
        def indyn(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def pashrIns(self) -> int:
            ...
        @pashrIns.setter
        def pashrIns(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def rmcGnss(self) -> int:
            ...
        @rmcGnss.setter
        def rmcGnss(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def rmcIns(self) -> int:
            ...
        @rmcIns.setter
        def rmcIns(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def thsIns(self) -> int:
            ...
        @thsIns.setter
        def thsIns(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def tss1Ins(self) -> int:
            ...
        @tss1Ins.setter
        def tss1Ins(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def vtgGnss(self) -> int:
            ...
        @vtgGnss.setter
        def vtgGnss(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def vtgIns(self) -> int:
            ...
        @vtgIns.setter
        def vtgIns(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def zdaGnss(self) -> int:
            ...
        @zdaGnss.setter
        def zdaGnss(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def zdaIns(self) -> int:
            ...
        @zdaIns.setter
        def zdaIns(self, arg1: typing.SupportsInt) -> None:
            ...
    class Port:
        """
        Members:
        
          none
        
          Serial1
        
          Serial2
        
          Serial1And2
        """
        Serial1: typing.ClassVar[NmeaOutput1.Port]  # value = <Port.Serial1: 1>
        Serial1And2: typing.ClassVar[NmeaOutput1.Port]  # value = <Port.Serial1And2: 3>
        Serial2: typing.ClassVar[NmeaOutput1.Port]  # value = <Port.Serial2: 2>
        __members__: typing.ClassVar[dict[str, NmeaOutput1.Port]]  # value = {'none': <Port.none: 0>, 'Serial1': <Port.Serial1: 1>, 'Serial2': <Port.Serial2: 2>, 'Serial1And2': <Port.Serial1And2: 3>}
        none: typing.ClassVar[NmeaOutput1.Port]  # value = <Port.none: 0>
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
    class Rate:
        """
        Members:
        
          Rate0Hz
        
          Rate1Hz
        
          Rate5Hz
        
          Rate10Hz
        
          Rate20Hz
        """
        Rate0Hz: typing.ClassVar[NmeaOutput1.Rate]  # value = <Rate.Rate0Hz: 0>
        Rate10Hz: typing.ClassVar[NmeaOutput1.Rate]  # value = <Rate.Rate10Hz: 10>
        Rate1Hz: typing.ClassVar[NmeaOutput1.Rate]  # value = <Rate.Rate1Hz: 1>
        Rate20Hz: typing.ClassVar[NmeaOutput1.Rate]  # value = <Rate.Rate20Hz: 20>
        Rate5Hz: typing.ClassVar[NmeaOutput1.Rate]  # value = <Rate.Rate5Hz: 5>
        __members__: typing.ClassVar[dict[str, NmeaOutput1.Rate]]  # value = {'Rate0Hz': <Rate.Rate0Hz: 0>, 'Rate1Hz': <Rate.Rate1Hz: 1>, 'Rate5Hz': <Rate.Rate5Hz: 5>, 'Rate10Hz': <Rate.Rate10Hz: 10>, 'Rate20Hz': <Rate.Rate20Hz: 20>}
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
    gnssSelect: ... | None
    mode: ... | None
    msgSelection: ...
    port: ... | None
    rate: ... | None
    def __init__(self) -> None:
        ...
class NmeaOutput2(vectornav.Registers.ConfigurationRegister):
    class GnssSelect:
        """
        Members:
        
          GnssA
        
          ActiveReceiver
        """
        ActiveReceiver: typing.ClassVar[NmeaOutput2.GnssSelect]  # value = <GnssSelect.ActiveReceiver: 1>
        GnssA: typing.ClassVar[NmeaOutput2.GnssSelect]  # value = <GnssSelect.GnssA: 0>
        __members__: typing.ClassVar[dict[str, NmeaOutput2.GnssSelect]]  # value = {'GnssA': <GnssSelect.GnssA: 0>, 'ActiveReceiver': <GnssSelect.ActiveReceiver: 1>}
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
    class Mode:
        """
        Members:
        
          V41GPID
        
          V23GPID
        
          V41SYSID
        """
        V23GPID: typing.ClassVar[NmeaOutput2.Mode]  # value = <Mode.V23GPID: 1>
        V41GPID: typing.ClassVar[NmeaOutput2.Mode]  # value = <Mode.V41GPID: 0>
        V41SYSID: typing.ClassVar[NmeaOutput2.Mode]  # value = <Mode.V41SYSID: 2>
        __members__: typing.ClassVar[dict[str, NmeaOutput2.Mode]]  # value = {'V41GPID': <Mode.V41GPID: 0>, 'V23GPID': <Mode.V23GPID: 1>, 'V41SYSID': <Mode.V41SYSID: 2>}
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
    class MsgSelection:
        @typing.overload
        def __init__(self) -> None:
            ...
        @typing.overload
        def __init__(self, arg0: typing.SupportsInt) -> None:
            ...
        @property
        def ggaGnss(self) -> int:
            ...
        @ggaGnss.setter
        def ggaGnss(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def ggaIns(self) -> int:
            ...
        @ggaIns.setter
        def ggaIns(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def gllGnss(self) -> int:
            ...
        @gllGnss.setter
        def gllGnss(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def gllIns(self) -> int:
            ...
        @gllIns.setter
        def gllIns(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def gsaGnss(self) -> int:
            ...
        @gsaGnss.setter
        def gsaGnss(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def gsvGnss(self) -> int:
            ...
        @gsvGnss.setter
        def gsvGnss(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def hdgIns(self) -> int:
            ...
        @hdgIns.setter
        def hdgIns(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def hdtIns(self) -> int:
            ...
        @hdtIns.setter
        def hdtIns(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def indyn(self) -> int:
            ...
        @indyn.setter
        def indyn(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def pashrIns(self) -> int:
            ...
        @pashrIns.setter
        def pashrIns(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def rmcGnss(self) -> int:
            ...
        @rmcGnss.setter
        def rmcGnss(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def rmcIns(self) -> int:
            ...
        @rmcIns.setter
        def rmcIns(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def thsIns(self) -> int:
            ...
        @thsIns.setter
        def thsIns(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def tss1Ins(self) -> int:
            ...
        @tss1Ins.setter
        def tss1Ins(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def vtgGnss(self) -> int:
            ...
        @vtgGnss.setter
        def vtgGnss(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def vtgIns(self) -> int:
            ...
        @vtgIns.setter
        def vtgIns(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def zdaGnss(self) -> int:
            ...
        @zdaGnss.setter
        def zdaGnss(self, arg1: typing.SupportsInt) -> None:
            ...
        @property
        def zdaIns(self) -> int:
            ...
        @zdaIns.setter
        def zdaIns(self, arg1: typing.SupportsInt) -> None:
            ...
    class Port:
        """
        Members:
        
          none
        
          Serial1
        
          Serial2
        
          Serial1And2
        """
        Serial1: typing.ClassVar[NmeaOutput2.Port]  # value = <Port.Serial1: 1>
        Serial1And2: typing.ClassVar[NmeaOutput2.Port]  # value = <Port.Serial1And2: 3>
        Serial2: typing.ClassVar[NmeaOutput2.Port]  # value = <Port.Serial2: 2>
        __members__: typing.ClassVar[dict[str, NmeaOutput2.Port]]  # value = {'none': <Port.none: 0>, 'Serial1': <Port.Serial1: 1>, 'Serial2': <Port.Serial2: 2>, 'Serial1And2': <Port.Serial1And2: 3>}
        none: typing.ClassVar[NmeaOutput2.Port]  # value = <Port.none: 0>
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
    class Rate:
        """
        Members:
        
          Rate0Hz
        
          Rate1Hz
        
          Rate5Hz
        
          Rate10Hz
        
          Rate20Hz
        """
        Rate0Hz: typing.ClassVar[NmeaOutput2.Rate]  # value = <Rate.Rate0Hz: 0>
        Rate10Hz: typing.ClassVar[NmeaOutput2.Rate]  # value = <Rate.Rate10Hz: 10>
        Rate1Hz: typing.ClassVar[NmeaOutput2.Rate]  # value = <Rate.Rate1Hz: 1>
        Rate20Hz: typing.ClassVar[NmeaOutput2.Rate]  # value = <Rate.Rate20Hz: 20>
        Rate5Hz: typing.ClassVar[NmeaOutput2.Rate]  # value = <Rate.Rate5Hz: 5>
        __members__: typing.ClassVar[dict[str, NmeaOutput2.Rate]]  # value = {'Rate0Hz': <Rate.Rate0Hz: 0>, 'Rate1Hz': <Rate.Rate1Hz: 1>, 'Rate5Hz': <Rate.Rate5Hz: 5>, 'Rate10Hz': <Rate.Rate10Hz: 10>, 'Rate20Hz': <Rate.Rate20Hz: 20>}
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
    gnssSelect: ... | None
    mode: ... | None
    msgSelection: ...
    port: ... | None
    rate: ... | None
    def __init__(self) -> None:
        ...
class ProtocolControl(vectornav.Registers.ConfigurationRegister):
    class AsciiAppendCount:
        """
        Members:
        
          none
        
          SyncInCount
        
          SyncInTime
        
          SyncOutCount
        
          GpsPps
        
          GpsTow
        """
        GpsPps: typing.ClassVar[ProtocolControl.AsciiAppendCount]  # value = <AsciiAppendCount.GpsPps: 4>
        GpsTow: typing.ClassVar[ProtocolControl.AsciiAppendCount]  # value = <AsciiAppendCount.GpsTow: 5>
        SyncInCount: typing.ClassVar[ProtocolControl.AsciiAppendCount]  # value = <AsciiAppendCount.SyncInCount: 1>
        SyncInTime: typing.ClassVar[ProtocolControl.AsciiAppendCount]  # value = <AsciiAppendCount.SyncInTime: 2>
        SyncOutCount: typing.ClassVar[ProtocolControl.AsciiAppendCount]  # value = <AsciiAppendCount.SyncOutCount: 3>
        __members__: typing.ClassVar[dict[str, ProtocolControl.AsciiAppendCount]]  # value = {'none': <AsciiAppendCount.none: 0>, 'SyncInCount': <AsciiAppendCount.SyncInCount: 1>, 'SyncInTime': <AsciiAppendCount.SyncInTime: 2>, 'SyncOutCount': <AsciiAppendCount.SyncOutCount: 3>, 'GpsPps': <AsciiAppendCount.GpsPps: 4>, 'GpsTow': <AsciiAppendCount.GpsTow: 5>}
        none: typing.ClassVar[ProtocolControl.AsciiAppendCount]  # value = <AsciiAppendCount.none: 0>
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
    class AsciiAppendStatus:
        """
        Members:
        
          none
        
          Ahrs
        
          Ins
        
          Imu
        
          Gnss1
        
          Gnss2
        
          Gnss3
        """
        Ahrs: typing.ClassVar[ProtocolControl.AsciiAppendStatus]  # value = <AsciiAppendStatus.Ahrs: 1>
        Gnss1: typing.ClassVar[ProtocolControl.AsciiAppendStatus]  # value = <AsciiAppendStatus.Gnss1: 4>
        Gnss2: typing.ClassVar[ProtocolControl.AsciiAppendStatus]  # value = <AsciiAppendStatus.Gnss2: 5>
        Gnss3: typing.ClassVar[ProtocolControl.AsciiAppendStatus]  # value = <AsciiAppendStatus.Gnss3: 6>
        Imu: typing.ClassVar[ProtocolControl.AsciiAppendStatus]  # value = <AsciiAppendStatus.Imu: 3>
        Ins: typing.ClassVar[ProtocolControl.AsciiAppendStatus]  # value = <AsciiAppendStatus.Ins: 2>
        __members__: typing.ClassVar[dict[str, ProtocolControl.AsciiAppendStatus]]  # value = {'none': <AsciiAppendStatus.none: 0>, 'Ahrs': <AsciiAppendStatus.Ahrs: 1>, 'Ins': <AsciiAppendStatus.Ins: 2>, 'Imu': <AsciiAppendStatus.Imu: 3>, 'Gnss1': <AsciiAppendStatus.Gnss1: 4>, 'Gnss2': <AsciiAppendStatus.Gnss2: 5>, 'Gnss3': <AsciiAppendStatus.Gnss3: 6>}
        none: typing.ClassVar[ProtocolControl.AsciiAppendStatus]  # value = <AsciiAppendStatus.none: 0>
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
    class AsciiChecksum:
        """
        Members:
        
          Checksum8bit
        
          Crc16bit
        """
        Checksum8bit: typing.ClassVar[ProtocolControl.AsciiChecksum]  # value = <AsciiChecksum.Checksum8bit: 1>
        Crc16bit: typing.ClassVar[ProtocolControl.AsciiChecksum]  # value = <AsciiChecksum.Crc16bit: 3>
        __members__: typing.ClassVar[dict[str, ProtocolControl.AsciiChecksum]]  # value = {'Checksum8bit': <AsciiChecksum.Checksum8bit: 1>, 'Crc16bit': <AsciiChecksum.Crc16bit: 3>}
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
    class ErrorMode:
        """
        Members:
        
          Ignore
        
          SendError
        
          AdorOff
        """
        AdorOff: typing.ClassVar[ProtocolControl.ErrorMode]  # value = <ErrorMode.AdorOff: 2>
        Ignore: typing.ClassVar[ProtocolControl.ErrorMode]  # value = <ErrorMode.Ignore: 0>
        SendError: typing.ClassVar[ProtocolControl.ErrorMode]  # value = <ErrorMode.SendError: 1>
        __members__: typing.ClassVar[dict[str, ProtocolControl.ErrorMode]]  # value = {'Ignore': <ErrorMode.Ignore: 0>, 'SendError': <ErrorMode.SendError: 1>, 'AdorOff': <ErrorMode.AdorOff: 2>}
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
    class SpiAppendCount:
        """
        Members:
        
          none
        
          SyncInCount
        
          SyncInTime
        
          SyncOutCount
        
          GpsPps
        
          GpsTow
        """
        GpsPps: typing.ClassVar[ProtocolControl.SpiAppendCount]  # value = <SpiAppendCount.GpsPps: 4>
        GpsTow: typing.ClassVar[ProtocolControl.SpiAppendCount]  # value = <SpiAppendCount.GpsTow: 5>
        SyncInCount: typing.ClassVar[ProtocolControl.SpiAppendCount]  # value = <SpiAppendCount.SyncInCount: 1>
        SyncInTime: typing.ClassVar[ProtocolControl.SpiAppendCount]  # value = <SpiAppendCount.SyncInTime: 2>
        SyncOutCount: typing.ClassVar[ProtocolControl.SpiAppendCount]  # value = <SpiAppendCount.SyncOutCount: 3>
        __members__: typing.ClassVar[dict[str, ProtocolControl.SpiAppendCount]]  # value = {'none': <SpiAppendCount.none: 0>, 'SyncInCount': <SpiAppendCount.SyncInCount: 1>, 'SyncInTime': <SpiAppendCount.SyncInTime: 2>, 'SyncOutCount': <SpiAppendCount.SyncOutCount: 3>, 'GpsPps': <SpiAppendCount.GpsPps: 4>, 'GpsTow': <SpiAppendCount.GpsTow: 5>}
        none: typing.ClassVar[ProtocolControl.SpiAppendCount]  # value = <SpiAppendCount.none: 0>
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
    class SpiAppendStatus:
        """
        Members:
        
          none
        
          Ahrs
        
          Ins
        
          Imu
        
          Gnss1
        
          Gnss2
        
          Gnss3
        """
        Ahrs: typing.ClassVar[ProtocolControl.SpiAppendStatus]  # value = <SpiAppendStatus.Ahrs: 1>
        Gnss1: typing.ClassVar[ProtocolControl.SpiAppendStatus]  # value = <SpiAppendStatus.Gnss1: 4>
        Gnss2: typing.ClassVar[ProtocolControl.SpiAppendStatus]  # value = <SpiAppendStatus.Gnss2: 5>
        Gnss3: typing.ClassVar[ProtocolControl.SpiAppendStatus]  # value = <SpiAppendStatus.Gnss3: 6>
        Imu: typing.ClassVar[ProtocolControl.SpiAppendStatus]  # value = <SpiAppendStatus.Imu: 3>
        Ins: typing.ClassVar[ProtocolControl.SpiAppendStatus]  # value = <SpiAppendStatus.Ins: 2>
        __members__: typing.ClassVar[dict[str, ProtocolControl.SpiAppendStatus]]  # value = {'none': <SpiAppendStatus.none: 0>, 'Ahrs': <SpiAppendStatus.Ahrs: 1>, 'Ins': <SpiAppendStatus.Ins: 2>, 'Imu': <SpiAppendStatus.Imu: 3>, 'Gnss1': <SpiAppendStatus.Gnss1: 4>, 'Gnss2': <SpiAppendStatus.Gnss2: 5>, 'Gnss3': <SpiAppendStatus.Gnss3: 6>}
        none: typing.ClassVar[ProtocolControl.SpiAppendStatus]  # value = <SpiAppendStatus.none: 0>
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
    class SpiChecksum:
        """
        Members:
        
          Off
        
          Checksum8bit
        
          Crc16bit
        """
        Checksum8bit: typing.ClassVar[ProtocolControl.SpiChecksum]  # value = <SpiChecksum.Checksum8bit: 1>
        Crc16bit: typing.ClassVar[ProtocolControl.SpiChecksum]  # value = <SpiChecksum.Crc16bit: 3>
        Off: typing.ClassVar[ProtocolControl.SpiChecksum]  # value = <SpiChecksum.Off: 0>
        __members__: typing.ClassVar[dict[str, ProtocolControl.SpiChecksum]]  # value = {'Off': <SpiChecksum.Off: 0>, 'Checksum8bit': <SpiChecksum.Checksum8bit: 1>, 'Crc16bit': <SpiChecksum.Crc16bit: 3>}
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
    asciiAppendCount: ... | None
    asciiAppendStatus: ... | None
    asciiChecksum: ... | None
    errorMode: ... | None
    spiAppendCount: ... | None
    spiAppendStatus: ... | None
    spiChecksum: ... | None
    def __init__(self) -> None:
        ...
class Serial(vectornav.Registers.MeasurementRegister):
    def __init__(self) -> None:
        ...
    @property
    def serialNum(self) -> int:
        ...
    @serialNum.setter
    def serialNum(self, arg0: typing.SupportsInt) -> None:
        ...
class SyncControl(vectornav.Registers.ConfigurationRegister):
    class SyncInEdge:
        """
        Members:
        
          RisingEdge
        
          FallingEdge
        """
        FallingEdge: typing.ClassVar[SyncControl.SyncInEdge]  # value = <SyncInEdge.FallingEdge: 1>
        RisingEdge: typing.ClassVar[SyncControl.SyncInEdge]  # value = <SyncInEdge.RisingEdge: 0>
        __members__: typing.ClassVar[dict[str, SyncControl.SyncInEdge]]  # value = {'RisingEdge': <SyncInEdge.RisingEdge: 0>, 'FallingEdge': <SyncInEdge.FallingEdge: 1>}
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
    class SyncInMode:
        """
        Members:
        
          Disable
        
          Count
        
          ImuSample
        
          AsyncAll
        
          Async0
        """
        Async0: typing.ClassVar[SyncControl.SyncInMode]  # value = <SyncInMode.Async0: 6>
        AsyncAll: typing.ClassVar[SyncControl.SyncInMode]  # value = <SyncInMode.AsyncAll: 5>
        Count: typing.ClassVar[SyncControl.SyncInMode]  # value = <SyncInMode.Count: 3>
        Disable: typing.ClassVar[SyncControl.SyncInMode]  # value = <SyncInMode.Disable: 0>
        ImuSample: typing.ClassVar[SyncControl.SyncInMode]  # value = <SyncInMode.ImuSample: 4>
        __members__: typing.ClassVar[dict[str, SyncControl.SyncInMode]]  # value = {'Disable': <SyncInMode.Disable: 0>, 'Count': <SyncInMode.Count: 3>, 'ImuSample': <SyncInMode.ImuSample: 4>, 'AsyncAll': <SyncInMode.AsyncAll: 5>, 'Async0': <SyncInMode.Async0: 6>}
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
    class SyncOutMode:
        """
        Members:
        
          none
        
          ImuStart
        
          ImuReady
        
          NavReady
        
          GpsPps
        """
        GpsPps: typing.ClassVar[SyncControl.SyncOutMode]  # value = <SyncOutMode.GpsPps: 6>
        ImuReady: typing.ClassVar[SyncControl.SyncOutMode]  # value = <SyncOutMode.ImuReady: 2>
        ImuStart: typing.ClassVar[SyncControl.SyncOutMode]  # value = <SyncOutMode.ImuStart: 1>
        NavReady: typing.ClassVar[SyncControl.SyncOutMode]  # value = <SyncOutMode.NavReady: 3>
        __members__: typing.ClassVar[dict[str, SyncControl.SyncOutMode]]  # value = {'none': <SyncOutMode.none: 0>, 'ImuStart': <SyncOutMode.ImuStart: 1>, 'ImuReady': <SyncOutMode.ImuReady: 2>, 'NavReady': <SyncOutMode.NavReady: 3>, 'GpsPps': <SyncOutMode.GpsPps: 6>}
        none: typing.ClassVar[SyncControl.SyncOutMode]  # value = <SyncOutMode.none: 0>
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
    class SyncOutPolarity:
        """
        Members:
        
          NegativePulse
        
          PositivePulse
        """
        NegativePulse: typing.ClassVar[SyncControl.SyncOutPolarity]  # value = <SyncOutPolarity.NegativePulse: 0>
        PositivePulse: typing.ClassVar[SyncControl.SyncOutPolarity]  # value = <SyncOutPolarity.PositivePulse: 1>
        __members__: typing.ClassVar[dict[str, SyncControl.SyncOutPolarity]]  # value = {'NegativePulse': <SyncOutPolarity.NegativePulse: 0>, 'PositivePulse': <SyncOutPolarity.PositivePulse: 1>}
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
    syncInEdge: ... | None
    syncInMode: ... | None
    syncOutMode: ... | None
    syncOutPolarity: ... | None
    def __init__(self) -> None:
        ...
    @property
    def resv1(self) -> int | None:
        ...
    @resv1.setter
    def resv1(self, arg0: typing.SupportsInt | None) -> None:
        ...
    @property
    def resv2(self) -> int | None:
        ...
    @resv2.setter
    def resv2(self, arg0: typing.SupportsInt | None) -> None:
        ...
    @property
    def syncInSkipFactor(self) -> int | None:
        ...
    @syncInSkipFactor.setter
    def syncInSkipFactor(self, arg0: typing.SupportsInt | None) -> None:
        ...
    @property
    def syncOutPulseWidth(self) -> int | None:
        ...
    @syncOutPulseWidth.setter
    def syncOutPulseWidth(self, arg0: typing.SupportsInt | None) -> None:
        ...
    @property
    def syncOutSkipFactor(self) -> int | None:
        ...
    @syncOutSkipFactor.setter
    def syncOutSkipFactor(self, arg0: typing.SupportsInt | None) -> None:
        ...
class SyncStatus(vectornav.Registers.MeasurementRegister):
    def __init__(self) -> None:
        ...
    @property
    def syncInCount(self) -> int:
        ...
    @syncInCount.setter
    def syncInCount(self, arg0: typing.SupportsInt) -> None:
        ...
    @property
    def syncInTime(self) -> int:
        ...
    @syncInTime.setter
    def syncInTime(self, arg0: typing.SupportsInt) -> None:
        ...
    @property
    def syncOutCount(self) -> int:
        ...
    @syncOutCount.setter
    def syncOutCount(self, arg0: typing.SupportsInt) -> None:
        ...
class UserTag(vectornav.Registers.ConfigurationRegister):
    tag: ... | None
    def __init__(self) -> None:
        ...
