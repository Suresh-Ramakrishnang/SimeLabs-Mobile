import os

import requests
from appium import webdriver
from appium.options.android import UiAutomator2Options


APPIUM_SERVER_URL = os.getenv("APPIUM_SERVER_URL", "http://127.0.0.1:4725")
APP_PACKAGE = os.getenv("ANDROID_APP_PACKAGE", "com.google.android.calculator")
APP_ACTIVITY = os.getenv(
    "ANDROID_APP_ACTIVITY",
    "com.android.calculator2.Calculator",
)
DEVICE_NAME = os.getenv("ANDROID_DEVICE_NAME", "Android Emulator")


def validate_appium_server():
    try:
        response = requests.get(f"{APPIUM_SERVER_URL}/status", timeout=5)
        response.raise_for_status()
    except Exception as exc:
        raise RuntimeError(
            f"Appium server is not reachable at {APPIUM_SERVER_URL}. "
            "Start Appium first using: appium -p 4725"
        ) from exc

    if "WinAppDriver" in response.text:
        raise RuntimeError(
            f"{APPIUM_SERVER_URL} belongs to WinAppDriver, not Appium. "
            "Use Appium on a different port, for example: appium -p 4725"
        )


def create_driver():
    validate_appium_server()

    options = UiAutomator2Options().load_capabilities(
        {
            "platformName": "Android",
            "appium:automationName": "UiAutomator2",
            "appium:deviceName": DEVICE_NAME,
            "appium:appPackage": APP_PACKAGE,
            "appium:appActivity": APP_ACTIVITY,
            "appium:noReset": True,
        }
    )

    return webdriver.Remote(
        command_executor=APPIUM_SERVER_URL,
        options=options,
    )
