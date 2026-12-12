from browser.browser_manager import BrowserManager
from config import AppConfig

def main():
	browser = BrowserManager()
	
	try:
		#start browser
		browser.start()
		
		#open configured website
		browser.open_website(AppConfig.TARGET_URL)
		
		print("\n Browser automation is running")
		
		#keep browser open untill user press Enter
		input("\n Press Enter to close the Browser")
	except Exception as error:
		print(f"Application error:{error}")
	
	finally:
		browser.close()

if __name__=="__main__":
	main()