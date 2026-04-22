vnsdkAssembly = NET.addAssembly('C:\vectornav-python\net\VnSdk_Net.dll');
import VNSDK.*

% PORT = 'COM4';
% BAUD = 115200;
% DT = 1/5;
% 
% sensor = Sensor();
% sensor.Connect(PORT, BAUD);
% 
% fprintf('Connected. Press Ctrl+C to stop...\n');
% 
% yprReg = Registers.Attitude.YawPitchRoll();
% magReg = Registers.IMU.Mag();
% 
% try
%     while true
%         drawnow;
% 
%         sensor.ReadRegister(yprReg);
%         sensor.ReadRegister(magReg);
% 
%         fprintf('Yaw: %.2f Pitch: %.2f Roll: %.2f | Mag: [%.2f %.2f %.2f]\n', ...
%             yprReg.yaw, yprReg.pitch, yprReg.roll, ...
%             magReg.magX, magReg.magY, magReg.magZ);
% 
%         pause(DT);
%     end
% 
% catch err
%     fprintf('\nInterrupted: %s\n', err.message);
% end
% 
% sensor.Disconnect();
% fprintf('Sensor disconnected.\n');

global vn_data

vn_data = zeros(1,9); % [ypr(3), mag(3), acc(3)]

sensor = VNSDK.Sensor();
sensor.Connect('COM4',115200);

ypr = VNSDK.Registers.Attitude.YawPitchRoll();
mag = VNSDK.Registers.IMU.Mag();
acc = VNSDK.Registers.IMU.Accel();
tick = 0;
while tick<100
    sensor.ReadRegister(ypr);
    sensor.ReadRegister(mag);
    sensor.ReadRegister(acc);

    vn_data = [ ...
        ypr.yaw, ypr.pitch, ypr.roll, ...
        mag.magX, mag.magY, mag.magZ, ...
        acc.accelX, acc.accelY, acc.accelZ];

    pause(0.05);
    tick=tick+1;
    fprintf("%i\n",tick);
end