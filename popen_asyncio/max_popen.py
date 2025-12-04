import profile
import subprocess
import asyncio
import logging


import colorlog
import shutil
import socket
import queue
import time



class Logger:
    def __init__(self, name, profile="lowvis", loglevel="DEBUG"):
        self.log = colorlog.getLogger(name)
        self.log.setLevel("DEBUG")

        # Let's create our handlers
        self.console = logging.StreamHandler()
        self.console.setLevel(loglevel)
        log_format = colorlog.ColoredFormatter(
            fmt="{log_color}{asctime} - {name:10s} - {levelname:10s} - {message}",
            style="{",
            datefmt="%H:%M:%S",
            log_colors=self.get_profile(profile),
        )
        self.console.setFormatter(log_format)
        self.log.addHandler(self.console)

    def format(self, record):
        log_fmt = self.FORMATS.get(record.levelno)
        formatter = logging.Formatter(log_fmt)
        return formatter.format(record)
    def warning(self, msg):
        self.log.warning(msg)
    def info(self, msg):
        self.log.info(msg)
    def debug(self, msg):
        self.log.debug(msg)
    def error(self, msg):
        self.log.error(msg)
    def get_profile(self, profile):
        profiles = {
            "highvis": {
                "DEBUG": "cyan",
                "INFO": "light_green",
                "WARNING": "light_yellow",
                "ERROR": "light_red",
                "CRITICAL": "light_red,bg_white"
            },
            "lowvis": {
                "DEBUG": "cyan",
                "INFO": "green",
                "WARNING": "yellow",
                "ERROR": "red",
                "CRITICAL": "red,bg_white"
            }
        }
        return profiles[profile]



class TCPServer:
    def __init__(self, port_range=(64000,64100), host: str = "127.0.0.1"):
        self.log = Logger(
            name="TCPSERVER",
            profile="highvis",
        )
        self.host = host
        self.log.info(f"Trying to find a free port in range {port_range} for {host}")
        try:
            port = self._select_free_port(port_range, host)
            self.log.info(f"Found free port {port}")
        except Exception as e:
            self.log.error(f"Failed to find a free port in range {port_range} for {host}")
            raise e
        self.port = port
        self.conn = None

    def _select_free_port(self, port_range, host):
        for port in range(port_range[0], port_range[1]):
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                try:
                    s.bind((host, port))
                    return port
                except OSError:
                    continue

    def open(self):
        self.log.debug(f"Threading process")
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.bind((self.host, self.port))
                s.listen()
                self.conn, addr = s.accept()
                self.log.info(f"Connected to {addr}, ready to rock and roll")

        except Exception as e:
            self.log.error(f"Failed to open TCPServer on {self.host}:{self.port}")
            raise e

    def listen_debug(self):
        self.log.info(f"Debug listener for data on {self.host}:{self.port} starting")
        with self.conn:
            while True:
                data = self.conn.recv(1024)
                if not data:
                    self.log.debug("No data from client, closing connection")
                    break
                self.log.debug(f"Received: {data.decode()}")

    def close(self):
        self.conn.close()



class MaxProcess:
    def __init__(self, maxima_path):
        self.maxima_path = maxima_path
        self.log = Logger(
            name="MAXRUN",
            profile="highvis",
        )
        self._validate()



    def _validate(self):
        path = shutil.which(self.maxima_path)
        if path is None:
            raise Exception(f"Maxima not found at {self.maxima_path}")
        else:
            self.log.info(f"Maxima found at {path}")

    async def run_maxima(self):
        self.log.info("Starting Maxima in background")
        self.maxima_process = await asyncio.create_subprocess_exec(
            self.maxima_path,
            stdin=asyncio.subprocess.PIPE,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )

        self.log.info("Maxima to do our bidding")
        self.maxima_process.stdin.write(b"2+2\n")
        print(self.maxima_process.stdout)
        return self.maxima_process


    def is_running(self):
        """Check if Maxima process is still running"""
        return self.maxima_process is not None and self.maxima_process.returncode is None

def main():
    log = Logger("MAIN")
    log.warning("Starting Main")
    print("Starting Main")
    max_runner = MaxProcess("maxima")


if __name__ == "__main__":
    log = Logger("MAIN")
    log.info("Starting TCPServer to connect Maxima to")
    tcp_server = TCPServer()
    tcp_server.open()
    tcp_server.listen_debug(),

    log.info("Started TCPServer")
    time.sleep(20)
    max_runner = MaxProcess("/opt/homebrew/bin/maxima")
    log.info("Created MaxRunner, lets start maxima in the backgrount")
    asyncio.run(max_runner.run_maxima())
    log.info("Started Maxima in asyncio loop")
    log.debug(f"Maxima is running {max_runner.is_running()}")

