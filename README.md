# Mobile Calculator Automation

This is a simple interview-friendly Appium + Python + Pytest project to automate the native Android Calculator app.

## Folder structure

```text
SimeLabs-Mobile/
|
|-- tests/
|   |-- test_calculator.py
|
|-- utils/
|   |-- driver_setup.py
|
|-- reports/
|
|-- screenshots/
|
|-- conftest.py
|-- pytest.ini
|-- requirements.txt
|-- README.md
```

## What this project does

1. Launches the Android Calculator app
2. Performs `(25 + 15) x 3 - 10`
3. Validates the final result
4. Clears the calculation
5. Generates an HTML report
6. Takes a screenshot automatically if the test fails

## Required installations

You already installed:

- Android Studio
- Appium

You also need:

- Python 3
- Android Emulator or real Android device
- Appium UiAutomator2 driver

## Install Python packages

```powershell
cd C:\Projects\SimeLabs-Mobile
python -m pip install -r requirements.txt
```

## Start Appium server

Use a different port from WinAppDriver:

```powershell
appium -p 4725
```

## Start Android emulator

Option 1: From Android Studio

- Open `Android Studio`
- Open `Device Manager`
- Start your emulator

Option 2: From command line

```powershell
emulator -list-avds
emulator -avd <your_avd_name>
```

Example:

```powershell
emulator -avd Pixel_7_API_35
```

## adb commands

Check devices:

```powershell
adb devices
```

If `adb` is not in PATH, use the full path:

```powershell
C:\Users\sures\AppData\Local\Android\Sdk\platform-tools\adb.exe devices
```

List packages containing calculator:

```powershell
adb shell pm list packages | findstr calculator
```

Find the launchable activity:

```powershell
adb shell cmd package resolve-activity --brief com.google.android.calculator
```

## How to identify app package and activity

For Google Calculator:

- Package: `com.google.android.calculator`
- Activity: `com.android.calculator2.Calculator`

If your emulator does not have Calculator:

1. Use a Google Play emulator image
2. Open Play Store
3. Install `Google Calculator`

## Desired capabilities used

These are configured in `utils/driver_setup.py`:

```python
{
    "platformName": "Android",
    "appium:automationName": "UiAutomator2",
    "appium:deviceName": "Android Emulator",
    "appium:appPackage": "com.google.android.calculator",
    "appium:appActivity": "com.android.calculator2.Calculator",
    "appium:noReset": True,
}
```

## Element locators used

This project uses resource-id locators because they are simple and stable.

- `digit_2`
- `digit_5`
- `digit_1`
- `digit_0`
- `digit_3`
- `op_add`
- `op_mul`
- `op_sub`
- `eq`
- `clr`
- `result_final`
- `formula`

The locator format is:

```python
com.google.android.calculator:id/<locator>
```

## Proper assertions

The test validates:

1. Final result should be `110`
2. Formula field should be empty after clear

## How to run the test

```powershell
cd C:\Projects\SimeLabs-Mobile
pytest
```

## HTML report

The report is created automatically because of `pytest.ini`.

Output file:

```text
reports/mobile_calculator_report.html
```

## Screenshot on failure

If the test fails, a screenshot is saved automatically in:

```text
screenshots/
```

## Environment variables

If you want to override values without changing code:

```powershell
$env:APPIUM_SERVER_URL="http://127.0.0.1:4725"
$env:ANDROID_DEVICE_NAME="Android Emulator"
$env:ANDROID_APP_PACKAGE="com.google.android.calculator"
$env:ANDROID_APP_ACTIVITY="com.android.calculator2.Calculator"
```

## Troubleshooting

### 1. Appium server not reachable

Start Appium:

```powershell
appium -p 4725
```

### 2. Port conflict with WinAppDriver

Do not use `4723` for Appium if WinAppDriver is already running there.
Use:

```powershell
appium -p 4725
```

### 3. No connected device

Run:

```powershell
adb devices
```

You must see an emulator or device in `device` state.

### 4. Calculator app not found

Install `Google Calculator` from Play Store on the emulator.

### 5. Wrong package or activity

Verify:

```powershell
adb shell pm list packages | findstr calculator
adb shell cmd package resolve-activity --brief com.google.android.calculator
```

### 6. Element not found

Most likely reasons:

- Different calculator app
- Different app version
- Wrong package name

In that case, inspect the app with Appium Inspector and update the locators.

## Interview explanation

If the interviewer asks why this framework is simple and good:

- One reusable driver file
- One test file
- One fixture file
- HTML reporting built into pytest
- Screenshot capture on failure
- Easy for beginners to understand
