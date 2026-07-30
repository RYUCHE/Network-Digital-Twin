from dataclasses import dataclass

@dataclass
class Device:
    resion : str
    hostname: str
    management_ip: str
    vendor: str
    model: str
    os_version: str
    eos_version: str
    eol_version: str