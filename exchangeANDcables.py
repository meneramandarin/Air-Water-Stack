import requests
from lxml import html
#from selenium import webdriver
#from PIL import Image
import time
from pyvirtualdisplay import Display
import StringIO
#from selenium.webdriver.common.keys import Keys
#from selenium.webdriver.common.action_chains import ActionChains
#from ------ imort ------

cables = 5101 #till 3979
page = requests.get("http://www.submarinecablemap.com")
tree = html.fromstring(page.content)

submarinecablescraper = True

while submarinecablescraper:
    #time(5s)
    cables = cables + 1
    #print cables
    DefineXpath = ('''//*[@id="content/text()"]''') [0]#('''//*[@id="ember%s//a/text()"]''' % cables) [0]
    cableXpath = tree.xpath(DefineXpath)
    print cableXpath
    #cableURL = ("http://www.submarinecablemap.com/") + DefineXpath
    #print cableURL
    if cables >= 5464: #//*[@id="ember5464"]
        submarinecablescraper = False


    #try:

        #screeenshot me HERE

#class submarinecablemap(Object):
    #def __init__(self, url):
        #page = requests.get(url)
		#tree = html.fromstring(page.content)
		#element_cables = browser.find_element_by_xpath('''//*[@id="map"]/div/div/div[1]/div[3]''')



#### OR OR OR OR OR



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
