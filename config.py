from pathlib import Path

#application root path
BASE_DIR = Path(__file__).resolve().parent
class AppConfig:
    DEBUG = True
    
    #website configuration
    TARGET_URL = "https://picsum.photos/"

    #Browser configuration
    BROWSERHEADLESS = False  # Set to True for headless mode
    BROWSER = "chrome"  # Options: "chrome", "firefox", "edge"

    #persistent browser profile
    BROWSER_PROFILE_DIR = BASE_DIR / "browser_profile"

    #download configuration
    DOWNLOAD_DIR = BASE_DIR / "downloads"

    #logging configuration
    LOG_DIR = BASE_DIR / "logs"

# Create required directories if they do not exist
AppConfig.BROWSER_PROFILE_DIR.mkdir(parents=True, exist_ok=True)
AppConfig.DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)
AppConfig.LOG_DIR.mkdir(parents=True, exist_ok=True)