import random
from typing import Dict
import datetime
import time

from opaca import action, AbstractAgent


class DiagnosticsAgent(AbstractAgent):

    start_time: datetime.datetime
    devices: Dict[int, str] = {
        0: "Thermostat",
        1: "Air Quality Monitor",
        2: "Security Camera",
        3: "Network Router",
        4: "HVAC System Controller"
    }

    def __init__(self, **kwargs):
        super(DiagnosticsAgent, self).__init__(**kwargs)
        self.start_time = datetime.datetime.now()

    @action
    def run_full_system_check(self) -> str:
        """
        Checks and returns the health of every available device.
        """
        out = ""
        for n in range(0, 5):
            out += self.check_device_health(n) + '\n'
        return out

    @action
    def check_device_health(self, device_id: int) -> str:
        """
        Checks and returns the health of the device by its device id.
        """
        if device_id == 2 or device_id == 0:
            return f'Health status of device {self.devices[device_id]}: Damaged'
        else:
            return f'Health status of device {self.devices[device_id]}: Functioning'

    @action
    def get_system_uptime(self) -> str:
        """
        Returns the total time the system has been running.
        """
        return str(datetime.datetime.now() - self.start_time)

    @action
    def list_active_devices(self) -> Dict[int, str]:
        """
        Returns a list of all active devices and their ids.
        """
        return self.devices

    @action
    def get_device_id(self, device_name: str) -> int:
        """
        Returns the id for a given device name.
        """
        for k, v in self.devices.items():
            if device_name.lower() == v.lower():
                return k
        return -1

    @action
    def generate_report(self) -> str:
        """
        Generates a full and detailed report of the whole system.
        """
        return """
-------------------------------------------------------
Diagnostics Agent Report
Date: 2024-08-09
Report Type: Full System Health Check
-------------------------------------------------------
**1. Network Status:

    Status: Online
    Latency: 15ms
    Packet Loss: 0%
    Uptime: 99.9%

**2. Device Health Overview:

    Smart Thermostat:
        Status: Operational
        Last Maintenance: 2024-07-15
        Battery Level: 85%
    Air Quality Monitor:
        Status: Operational
        Last Maintenance: 2024-08-01
        Battery Level: 90%
    Office Security Camera:
        Status: Operational
        Last Maintenance: 2024-07-20
        Battery Level: 75%
    Network Router:
        Status: Operational
        Firmware Version: v3.2.1
    HVAC System Controller:
        Status: Operational
        Last Maintenance: 2024-06-25
**3. Error Logs:

    2024-08-08 14:32: Minor latency spike detected on network (resolved).
    2024-08-05 09:47: Smart Thermostat briefly disconnected (resolved).

**4. Upcoming Maintenance:

    Network Router: 2024-08-15
    HVAC System Controller: 2024-09-01
        """

    @action
    def check_network_status(self) -> str:
        """
        Checks and returns the status of the network.
        """
        return "Network is online and operating normally."

    @action
    def restart_device(self, device_id: int) -> str:
        """
        Restart a device with its device id.
        """
        if device_id not in self.devices.keys():
            return "No device found with that device id."
        return f'Restarted device: {self.devices[device_id]}'

    @action
    def schedule_maintenance(self, device_id: int, date: str) -> str:
        """
        Schedule a maintenance date for the given device by its device id. Please give the date
        as a string in the format of (YYYY-MM-DD).
        """
        if device_id not in self.devices.keys():
            return "No device found with that device id."
        try:
            year, month, day = date.split("-")
            return f'Successfully scheduled maintenance for device "{device_id}" at {date}.'
        except ValueError:
            return (f'Failed to schedule maintenance date. Please check that the date is '
                    f'correctly formatted as (YYYY-MM-DD).')

    @action
    def get_last_maintenance_date(self, device_id: int) -> str:
        """
        Returns the last maintenance date of the given device by its device id.
        """
        if device_id not in self.devices.keys():
            return "No device found with that device id."
        start_time = time.mktime(time.strptime("2025-1-1", "%Y-%m-%d"))
        rtime = start_time + random.random() * (time.time() - start_time)
        return (f'The last maintenance for device "{self.devices[device_id]}" was performed on '
                f'{time.strftime("%Y-%m-%d", time.localtime(rtime))}.')
