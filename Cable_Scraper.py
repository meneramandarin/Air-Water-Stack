from selenium import webdriver
from PIL import Image
import time
from pyvirtualdisplay import Display
import requests
import StringIO
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains

def allimages():

# make window invisible

	display = Display(size=(1440, 900))
	display.start()

#define browsers

	#satellite 1

	browser1 = webdriver.Chrome('/usr/local/chromedriver-Linux64')

	browser1.execute_script('''window.open();''')
	fourth_window = browser1.window_handles[0]
	browser1.switch_to.window(fourth_window)
	browser1.get('http://www.submarinecablemap.com/')

	browser1.switch_to.window(fourth_window)
	element_cables = browser1.find_element_by_xpath('''//*[@id="ember633"]//a/@href''') 



	cableXpath = tree.xpath(DefineXpath)
	print cableXpath

allimages()
