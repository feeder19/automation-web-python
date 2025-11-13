# 🧪 Automation Testing with Pytest (Selenium + Appium)

This repository contains **automation test suites** for both **Web** and **Mobile** applications, built using [Pytest](https://docs.pytest.org/), [Selenium](https://www.selenium.dev/), and [Appium](https://appium.io/).

---

## 📋 Requirements

Before running the tests, make sure the following dependencies are installed on your system:

| Dependency | Minimum Version | Description |
|-------------|----------------|--------------|
| **Python** | `3.10+` | Core runtime for automation scripts |
| **pip** | Latest | Python package manager |
| **pytest** | `7.0+` | Test runner |
| **selenium** | `4.22+` | Web automation library |
| **appium-python-client** | `3.2+` | Appium client for mobile testing |
| **Appium Server** | `2.x+` | Required for running mobile tests |
| **Node.js** | `v20+` | Needed to run Appium server |
| **Android SDK** | Latest | For Android automation |
| **Browser Drivers** | ChromeDriver, GeckoDriver, etc. | Required for Selenium tests |


---

## ⚙️ Installation Steps

### 1️⃣ Clone the Repository
```bash
git clone <your-repo-url>
cd <project-folder>
```

## Create and Activate Virtual Environment
``` bash
# Create virtual environment
python -m venv venv

# Activate (Mac/Linux)
source venv/bin/activate
```

## 🔹 Run in Headed Mode (for Selenium Web)
``` bash
pytest --platform=web -v
```

## 🔹 Run in Real Devices (for Appium Mobile)
``` bash
pytest --platform=android -v
```

## check Desired Capabilities
```
desired_caps = {
    "platformName": "Android",
    "automationName": "UiAutomator2",
    "deviceName": "emulator-5554",
    "app": "/path/to/your/app.apk",
    "appWaitActivity": "*.*",
    "newCommandTimeout": 300
}
``` 
