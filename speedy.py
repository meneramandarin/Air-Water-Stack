import sys
from PyQt4.QtGui import *
from PyQt4.QtCore import *
from PyQt4.QtWebKit import *
from lxml import html
from multiprocessing import Value


#speedofbackground, code from https://impythonist.wordpress.com/2015/01/06/ultimate-guide-for-scraping-javascript-rendered-web-pages/

class Render(QWebPage):
  def __init__(self, url):
    #self.setAttribute(QtCore.Qt.WA_DeleteOnClose)
    self.app = QApplication(sys.argv)
    QWebPage.__init__(self)
    self.loadFinished.connect(self._loadFinished)
    self.mainFrame().load(QUrl(url))
    self.app.exec_()

  def _loadFinished(self, result):
    self.frame = self.mainFrame()
    self.app.quit()

  def load_url(self, url):
    self.mainFrame().load(QUrl(url))
    self.app.exec_()


def speedy(speed_num):

    url = 'https://www.akamai.com/de/de/solutions/intelligent-platform/visualizing-akamai/real-time-web-monitor.jsp'
    r2 = Render(url)  # calls class
    result = r2.frame.toHtml()  # result is a QString.
    formatted_result = str(result.toAscii())  # QString should be converted to string before processed by lxml
    tree = html.fromstring(formatted_result)
    for i, obj in enumerate(speed_num):
        perc = 0
        if i>0:
            traffic = tree.xpath('''//*[@id="traffic"]/div/ul/li[%s]/div[2]/ul''' % i)

            for id in traffic[0]:
                perc += float(id[0].text.strip('%'))

            obj.value = perc

        else:
            traffic = tree.xpath('''//*[@id="traffic_legend"]/div/div[3]/span/text()''')
            perc = float(traffic[0].strip('%'))
            # try:
            #     a, b, c = map(str, traffic[0])
            #
            #     perc = float(a + b)
            # except:
            #     a, b = map(str, traffic[0])
            #     perc = float(a)

            obj.value = perc

# PUT INTO RENDER! so it can move according to this script!!!!
