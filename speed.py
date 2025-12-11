import sys
from PyQt4.QtGui import *
from PyQt4.QtCore import *
from PyQt4.QtWebKit import *
from lxml import html

#speedofbackground, code from https://impythonist.wordpress.com/2015/01/06/ultimate-guide-for-scraping-javascript-rendered-web-pages/

url = 'https://www.akamai.com/de/de/solutions/intelligent-platform/visualizing-akamai/real-time-web-monitor.jsp'
r2 = Render(url) #calls class
result = r2.frame.toHtml() #result is a QString.
formatted_result = str(result.toAscii()) #QString should be converted to string before processed by lxml
tree = html.fromstring(formatted_result)
traffic = tree.xpath('''//*[@id="traffic_legend"]/div/div[3]/span/text()''')

try:
    a,b,c = map(str,traffic[0])

    speedofbackground = int(a+b) * 0.001
except:
    a,b = map(str,traffic[0])
    speedofbackground = int(a) * 0.001

print speedofbackground




# PUT INTO RENDER! so it can move according to this script!!!!
