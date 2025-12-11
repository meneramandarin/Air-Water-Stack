from selenium import webdriver
from PIL import Image
import time
from pyvirtualdisplay import Display
import requests
import StringIO
import pygame
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains


# changes to former script:
# -> now saves images in buffer, and then cropes, so actually only saves once
# -> opens several tabs instead of browsers! way better for CPU!


# function for all images

def allimages(images_cropped):


# make window invisible

	#display = Display(size=(1440, 900))
	#display.start()

#define browsers

	#satellite 1

	browser1 = webdriver.Firefox()#Chrome('/usr/local/chromedriver-Linux64')
	first_window = browser1.window_handles[0] #opens in different tabs
	browser1.get('https://in-the-sky.org/satmap_globe.php')

	browser1.execute_script('''window.open();''')
	second_window = browser1.window_handles[1]
	browser1.switch_to.window(second_window)
	browser1.get('https://in-the-sky.org/satmap_worldmap.php')




	while True:

# get xpaths of screenshot elements & definig elements & Define size and location of elements

		browser1.switch_to.window(first_window)
		element_map = browser1.find_element_by_xpath('''/html/body/div[1]/div[3]/div[1]/div[1]/div/div[2]/div[3]/div/div[1]/canvas''')
		element_navbar = browser1.find_element_by_xpath('''//*[@id="navbar-header"]''')

		location_map = element_map.location
		size_map = element_map.size
		location_navbar = element_navbar.location
		size_navbar = element_navbar.size


		browser1.switch_to.window(second_window)
		element_map2 = browser1.find_element_by_xpath('''/html/body/div[1]/div[3]/div[1]/div[1]/div/div[2]/div[3]/div/div/div/div/div[1]/div[3]''')
		element_navbar2 = browser1.find_element_by_xpath('''//*[@id="navbar-header"]''')

		location_map2 = element_map2.location
		size_map2 = element_map2.size
		location_navbar2 = element_navbar2.location
		size_navbar2 = element_navbar2.size



# get locations from object from xpath

		left_map = location_map['x']
		top_map = location_map['y']
		right_map = location_map['x'] + size_map['width']

		left_map2 = location_map2['x']
		top_map2 = location_map2['y']
		right_map2 = location_map2['x'] + size_map2['width']


# scroll or not

		browser1.switch_to.window(first_window)
		scroll_height = top_map - size_navbar['height']
		browser1.execute_script("window.scrollTo(0, %s);" % scroll_height)

		browser1.switch_to.window(second_window)
		scroll_height2 = top_map2 - size_navbar2['height']
		browser1.execute_script("window.scrollTo(0, %s);" % scroll_height2)


# Save screenshot

		browser1.switch_to.window(first_window)


		im = browser1.get_screenshot_as_png()
		tempBuff = StringIO.StringIO()				#doesn't save images anymore, but keeps them in buffer
		tempBuff.write(im)
		tempBuff.seek(0)
		im = Image.open(tempBuff)

		browser1.switch_to.window(second_window)
		im2 = browser1.get_screenshot_as_png()
		tempBuff = StringIO.StringIO()
		tempBuff.write(im2)
		tempBuff.seek(0)
		im2 = Image.open(tempBuff)



# Calculate x and x coordinates for cropping from xpath

		left = left_map
		top = size_navbar['height']
		right = right_map
		bottom = top + size_map['height']

		left2 = left_map2
		top2 = size_navbar2['height']
		right2 = right_map2
		bottom2 = top + size_map2['height']


# Crop & Save
		images_cropped.value = 0
		im = im.crop((int(left), int(top), int(right), int(bottom)))
		im.save('images/satellites1_screenshot.bmp')	#saves images now only once, after cropping instead of saving twice

		im2 = im2.crop((int(left2), int(top2), int(right2), int(bottom2)))
		im2.save('images/satellites2_screenshot.bmp')


# This part is done

# Internet traffic image via request & xpath

		#r = requests.get('http://www.internettrafficreport.com/gifs/tr_map_global.gif')
		#r.content
		#i = Image.open(StringIO.StringIO(r.content))
		#i.save('images/imageinternettraffic.bmp')

		images_cropped.value = 1


#time.sleep(3)

# calling the function here UNCALL IF YOU CALL FROM MAIN SCRIPT
#allimages()
