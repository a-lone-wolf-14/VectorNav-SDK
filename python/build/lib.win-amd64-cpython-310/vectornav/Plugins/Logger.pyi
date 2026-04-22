"""
Logger Module
"""
from __future__ import annotations
import vectornav
__all__: list[str] = ['SimpleLogger']
class SimpleLogger:
    def __init__(self, arg0: vectornav.ByteBuffer, arg1: vectornav.Path) -> None:
        ...
    def isLogging(self) -> bool:
        ...
    def numBytesLogged(self) -> int:
        ...
    def start(self) -> bool:
        ...
    def stop(self) -> None:
        ...
