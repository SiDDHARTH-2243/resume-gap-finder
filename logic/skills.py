# logic/skills.py
# JOB: A curated master list of real skills we care about.
# Add or remove freely — this is the "brain's vocabulary".

# Keep everything lowercase. Order doesn't matter.
KNOWN_SKILLS = [
    # Languages
    "python", "c++", "embedded c", "java", "javascript", "sql", "assembly",
    "shell scripting", "c",

    # Embedded / hardware
    "esp32", "stm32", "arm cortex", "arduino", "raspberry pi", "jetson nano",
    "pcb design", "freertos", "rtos", "microcontroller",

    # Robotics / control
    "ros", "ros 2", "pid controller", "kinematics", "motor control",
    "bldc", "stepper motor", "servo", "pwm",

    # Protocols / sensors
    "uart", "i2c", "spi", "can bus", "mqtt", "bluetooth", "ble", "wifi",
    "imu", "lidar", "rotary encoder",

    # Tools
    "platformio", "kicad", "matlab", "simulink", "git", "github",
    "oscilloscope", "logic analyzer", "linux",

    # Cloud / DevOps (the stuff the job wanted that resume lacked)
    "aws", "azure", "gcp", "docker", "kubernetes", "cloud",
    "ci/cd", "terraform",

    # Data / ML
    "machine learning", "deep learning", "tensorflow", "pytorch",
    "data analysis", "pandas", "numpy",

    # General professional
    "firmware development", "communication", "project management",
    "agile", "scrum", "leadership", "predictive maintenance",
]