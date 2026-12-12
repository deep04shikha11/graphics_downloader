from playwright.sync_api import sync_playwright
from config import AppConfig
class BrowserManager:
	def __init__(self):
		self.playwright = None
		self.context = None
		self.page = None
	
	def start(self):
		""" Launch Chromium with a persistant browser profile """
		print("Starting browser")
		self.playwright = sync_playwright().start()
		self.context = (
			self.playwright.chromium.launch_persistent_context(
				user_data_dir = str(AppConfig.BROWSER_PROFILE_DIR),
								headless=AppConfig.BROWSERHEADLESS,
								accept_downloads=True
			)
		)
		
		#Reuse as existing page or create a new one
		if self.context.pages:
			self.page = self.context.pages[0]
		else:
			self.page = self.context.new_page()
		print("Browser startded successfully")
		return self.page
		
	def open_website(self,url):
		"""Navigate to requested website"""
		if self.page is None:
			raise RuntimeError("Browser not started")
		
		print(f"Opening website:{url}")
		self.page.goto(url, wait_until="domcontentloaded",timeout=60000)
		
		print("Website opened successfully")
	
	def close(self):
		"""close browser resource safely"""
		print("Closing browser")
		try:
			if self.context is not None:
				self.context.close()
				
		finally:
			self.context = None
			self.page = None
			
			if self.playwright is not None:
				self.playwright.stop()
				self.playwright = None
		
		print("Browser closed successfully")
	
