# TO DO

#GET LATEST BACKGROUND THIN ARGHHHHH

# change size, location, speed of elements
# determine logic according to which elements pop up, less elements, running faster, but change a lot as well, or CHANGE ACCORDING TO TRAFFIC RATER?? yes :)



import pygame, OpenGL
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import cv2
from PIL import Image
from video_streamer import video_streamer
from video_framer import video_framer
from allimages_new import allimages
#IMPORT BACKGROUND!   ----->>> thread!

#speed scraper libraries

import time
import thread
import sys
#from PyQt4.QtGui import *
#from PyQt4.QtCore import *
#from PyQt4.QtWebKit import *
from lxml import html

# frame per second rate

fps = 30

# video streams call first video stramer, instance of video streamer functoin, link as firs parameter, and name as second

nasa_video_streamer = video_streamer("https://www.youtube.com/watch?v=ddFvjfvPnqk", 'nasa_stream.bin')
#coral_video_streamer = video_streamer("https://www.youtube.com/watch?v=j841CHAewLo", 'coral_stream.bin')
aquarium_video_streamer = video_streamer("https://www.youtube.com/watch?v=DyOYBUKxhlA", 'aquarium_stream.bin' )

#thread means several loops can run at the same time, otherwise stream bin would download forever ad not move on

thread.start_new_thread(nasa_video_streamer.streamBin, ())
#thread.start_new_thread(coral_video_streamer.streamBin, ())
thread.start_new_thread(aquarium_video_streamer.streamBin, ())
thread.start_new_thread(allimages, ())

nasa_video_framer = video_framer(nasa_video_streamer.filename)
#coral_video_framer = video_framer(coral_video_streamer.filename)
aquarium_video_framer = video_framer(aquarium_video_streamer.filename)

# main loads main rendering operations, creates matrix etc. has to be at the beginning

def main():
    pygame.init()  # pygame function which initializes the process
    #frame = 0
    width = 1000
    height = 720
    pygame.display.set_mode((width, height), DOUBLEBUF | OPENGL)  # size of screen, mode of screen
    glEnable(GL_POLYGON_SMOOTH) # to make images less pixelized
    glMatrixMode(GL_MODELVIEW)  # treat each element individually
    glPixelStorei(GL_UNPACK_ALIGNMENT, 1);
    glLoadIdentity()  # loads identity matrix, which tells it it's at 0,0,0
    gluPerspective(1, 1360 / 737, 0.0,
                   100)  # gives matrix perspective. tells it where the screen is in that space https://www.opengl.org/sdk/docs/man2/xhtml/gluPerspective.xml

    glTranslatef(0, 0, -50)  # camera goes back to see everything smaller -50
    glScalef(0.15, 0.15, 0)  # scales the perspective down, of the whole camera view
main()

# ImageClass load all the images inside, self is the image class, gets replaced when calling the function with e.g. background_image etc., image class is an object, assigns then e.g. width to background_image etc.

class imageClass(object):
    def __init__(self, path):
        self.path = path
        self.image = pygame.image.load(self.path)
        self.textureData = pygame.image.tostring(self.image, "RGB", 1)
        self.width = self.image.get_width()
        self.height = self.image.get_height()
    def updateImage(self):
        try:
            self.image = pygame.image.load(self.path)
            self.textureData = pygame.image.tostring(self.image, "RGB", 1)
        except:
            print('a')

# Load Images

background_image = imageClass('background_tile_map.bmp')
satellites1_image = imageClass('images/satellites1_screenshot.bmp')
satellites2_image = imageClass('images/satellites2_screenshot.bmp')
boat_image = imageClass('images/boat_screenshot.bmp')
image_internet_traffic = imageClass('images/imageinternettraffic.bmp')
#image_cables = imageClass('images/cables_screenshot.bmp')

# change put inside video texture, and put it into superwall

texture_id = glGenTextures(4)

# for speed of images and videos

translate_map = 0
translate_boat = 0
translate_satellites1 = 0
translate_satellites2 = 0
translate_aquarium = 0
translate_image_internet_traffic = 0
#translate_cables = 0

# similar to superwall, opengl stuff

def video_texture_player(tx_image, x, y, texture_offset): # tx_image gets from video framer, x,y, coordinates, texture_offset is about ID
    tx_image = cv2.flip(tx_image, 0)    #cv returns flipped image, flip back
    tx_image = Image.fromarray(tx_image)   # creates image of frame
    ix = tx_image.size[0]      #width
    iy = tx_image.size[1]      # height
    tx1_image = pygame.image.fromstring(tx_image.tobytes(), tx_image.size, tx_image.mode)    # make it openGL compatible
    tx2_image = pygame.image.tostring(tx1_image, 'RGB', 0)      # same

    # create texture
    glBindTexture(GL_TEXTURE_2D, texture_id[texture_offset])
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)
    glTexImage2D(GL_TEXTURE_2D, 0, GL_RGB, ix, iy, 0, GL_BGR, GL_UNSIGNED_BYTE, tx2_image)
    glEnable(GL_TEXTURE_2D)  # enables drawing/ texture


    #glBindTexture(GL_TEXTURE_2D, texture_id[texture_offset])
    glBegin(GL_QUADS)
    glTexCoord2f(0,
                 0)  # coordinates of image of texture in the file, gives it coordinates on the text, always between 0 and 1
    glVertex3f(-4 + x, -4 + y,
               -16)  # starts at 0,0,0 and then gives it its volume in space, when changed image gets really weird, not cool for this project but maybe another time?
    glTexCoord2f(0, 1)
    glVertex3f(-4 + x, 4 + y, -16)
    glTexCoord2f(1, 1)
    glVertex3f(4 + x, 4 + y, -8)
    glTexCoord2f(1, 0)
    glVertex3f(4 + x, -4 + y, -8)
    glEnd()
    #glDeleteTextures(texture_id[texture_offset])

def superwall(textureDatai, widthi, heighti, x, y, texture_offset):  # superwall defines what to do with image, texturedata, width, and height, will be used later when calling superwall function. (look for "wall" example online). the x is for moving in general, makes space right next to the visible image so the images can move from the right to the left and y for position in space for visible image itself.

    glBindTexture(GL_TEXTURE_2D, texture_id[texture_offset])  # image is a 2D texture
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR)  # sets parameters for scaling the images
    glTexImage2D(GL_TEXTURE_2D, 0, GL_RGB, widthi, heighti, 0, GL_RGB, GL_UNSIGNED_BYTE,
                 textureDatai)  # width, height, color, and texture data
    glEnable(GL_TEXTURE_2D)  # enables drawing/ texture

    # next one kick of drawing process

    glBegin(GL_QUADS)
    glTexCoord2f(0,
                 0)  # coordinates of image of texture in the file, gives it coordinates on the text, always between 0 and 1
    glVertex3f(-4 + x, -4 + y,
               -16)  # starts at 0,0,0 and then gives it its volume in space, when changed image gets really weird, not cool for this project but maybe another time?
    glTexCoord2f(0, 1)
    glVertex3f(-4 + x, 4 + y, -16)
    glTexCoord2f(1, 1)
    glVertex3f(4 + x, 4 + y, -8)
    glTexCoord2f(1, 0)
    glVertex3f(4 + x, -4 + y, -8)
    glEnd()

    #glDeleteTextures(texture_id[texture_offset])

#speedofbackground, code from https://impythonist.wordpress.com/2015/01/06/ultimate-guide-for-scraping-javascript-rendered-web-pages/

class Render(QWebPage):
  def __init__(self, url):
    self.app = QApplication(sys.argv)
    QWebPage.__init__(self)
    self.loadFinished.connect(self._loadFinished)
    self.mainFrame().load(QUrl(url))
    self.app.exec_()

  def _loadFinished(self, result):
    self.frame = self.mainFrame()
    self.app.quit()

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

# LOOP FOR IMAGES & VIDEOS

while True:
    for event in pygame.event.get():
       if event.type == pygame.KEYDOWN:
           if event.key == pygame.K_ESCAPE:
               pygame.quit()
       if event.type == pygame.QUIT:
           pygame.quit()
    glClear(
        GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)  # clears screen, so moving images don't leave a track behind them.

    # Background

    glPushMatrix()  # creates matrix to display
    glTranslatef(translate_map, 0, 0)  # moves image to the side
    superwall(background_image.textureData, background_image.width, background_image.height, 0, 0, 3)  # first background main
    superwall(background_image.textureData, background_image.width, background_image.height, 8, 0, 3)  # this is for the background image to be able to move, 2nd image next to main one
    glPopMatrix()

    # nasa_video_framer

    glPushMatrix()
    glTranslatef(translate_aquarium, 0, 0)
    glScalef(0.25, 0.25, 0)
    if(time.time()>=nasa_video_framer.old_time+(1./fps)):      #call video framer that took time, time now is bigger than old time, if it's biger or equal, old time + 1 / frames per second aka 30. each frame to be rendered 1 second divided by 30. add to old time. if now if bigger than last we rendered the frame,
        nasa_video_framer.old_time = time.time()               # last time frame is getting rendered
        try:
            video_texture_player(nasa_video_framer.get_video_frame(), -6, -7, 0)    # give frame, gets from nasa vidoe framer
        except Exception as ex:
            print(ex.message)

    glPopMatrix()

    # coral_video_framer

    #glPushMatrix()
    #glTranslatef(translate_map, 0, 0)
    #glScalef(0.15, 0.15, 0)
    #if(time.time()>=coral_video_framer.old_time+(1./fps)):
        #coral_video_framer.old_time = time.time()
        #try:
            #video_texture_player(coral_video_framer.get_video_frame(), 0, 0, 1)
        #except Exception as ex:
            #print(ex.message)
    #glPopMatrix()

    # aquarium_video_framer

    glPushMatrix()
    glTranslatef(translate_aquarium, 0, 0)
    glScalef(0.16, 0.16, 0)
    if(time.time()>=aquarium_video_framer.old_time+(1./fps)):
        aquarium_video_framer.old_time = time.time()
        try:
            video_texture_player(aquarium_video_framer.get_video_frame(), 12, 12, 1)
        except Exception as ex:
            print(ex.message)
    glPopMatrix()

    # satellites 1 POSITION OKAY the one with the whole globe

    glPushMatrix()
    glTranslatef(translate_satellites1, 0, 0)
    glScalef(0.22, 0.22, 0)
    satellites1_image.updateImage()
    superwall(satellites1_image.textureData, satellites1_image.width, satellites1_image.height, 3, -11, 2)
    glPopMatrix()

    # satellites 2

    glPushMatrix()
    glTranslatef(translate_satellites2, 0, 0)
    glScalef(0.17, 0.2, 0)
    satellites2_image.updateImage()
    superwall(satellites2_image.textureData, satellites2_image.width, satellites2_image.height, 25, -3, 2) # 2 is trexture id any number from 0 to 3
    glPopMatrix()

    # boat_image POSITION OKAY

    glPushMatrix()
    glTranslatef(translate_boat, 0, 0)
    glScalef(0.23, 0.18, 0)
    boat_image.updateImage()
    superwall(boat_image.textureData, boat_image.width, boat_image.height, 10, 12, 2)
    glPopMatrix()

    # image_internet_traffic

    glPushMatrix()
    glTranslatef(translate_image_internet_traffic, 0, 0)
    glScalef(0.15, 0.15, 0)
    image_internet_traffic.updateImage()
    superwall(image_internet_traffic.textureData, image_internet_traffic.width, image_internet_traffic.height, 10, 10, 2)
    glPopMatrix()

    # image_cables

    #glPushMatrix()
    #glTranslatef(translate_cables, 0, 0)
    #glScalef(0.2, 0.3, 0)
    #image_cables.updateImage()
    #superwall(image_cables.textureData, image_cables.width, image_cables.height, 10, 10, 2)
    #glPopMatrix()

    # SPEEEEED

    # Background speed

    if (translate_map >= -8):  # -8 is when camera jumps back and movement starts again
        translate_map -= speedofbackground   # uses number from speed scraper
    else:
        translate_map = 0

    # translate_aquarium

    if(translate_aquarium>=-15):
        translate_aquarium-= 0
    else:
        translate_aquarium=0

    # translate_satellites1

    if(translate_satellites1>=-25):
        translate_satellites1-= 0.2
    else:
        translate_satellites1=0

    # translate_satellites2

    if(translate_satellites2>=-15):
        translate_satellites2-= 0.08
    else:
        translate_satellites2=0

    # translate_boat

    if(translate_boat>=-13):
        translate_boat-= 0.06
    else:
        translate_boat=0

    # translate_image_internet_traffic

    if(translate_image_internet_traffic>=-15):
        translate_image_internet_traffic-= 0.25
    else:
        translate_image_internet_traffic=0

    # translate_cables

    #if(translate_cables>=-4):
        #translate_cables-= 0.006
    #else:
        #translate_cables=0


# THE END

    pygame.display.flip()
