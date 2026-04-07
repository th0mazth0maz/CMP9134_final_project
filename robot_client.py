import threading

# Derived from: https://medium.com/@minuray10/singleton-design-pattern-in-python-47d90fd27365 [accessed 6th March 2026]
class RobotConnection:
    _instance = None
    _lock = threading.Lock()

    @staticmethod
    def get_instance():
        if RobotConnection._lock:
            if RobotConnection._instance is None:
                with RobotConnection._lock:
                    if RobotConnection._instance is None:
                        RobotConnection._instance = RobotConnection()
            return RobotConnection._instance
        
# Usage
robot_connectionon = RobotConnection.get_instance()