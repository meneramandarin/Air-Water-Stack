import pygame, OpenGL
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import cv2
from PIL import Image
from video_streamer import video_streamer
from video_framer import video_framer
from allimages_new import allimages
from speedy import speedy
from conti_cables import conti
import random
from pyvirtualdisplay import Display

#IMPORT BACKGROUND!   ----->>> thread!

#speed scraper libraries

from multiprocessing import Manager, Value
from ctypes import c_float, c_bool
global perc

from multiprocessing import Process
import time
import thread
import sys
from PyQt4.QtGui import *
from PyQt4.QtCore import *
from PyQt4.QtWebKit import *
from lxml import html
width_screen = 1366
height_screen = 768

manager = Manager()
traffic_speed_aka = [manager.Value(c_float, 0) for _ in range(7)]
traffic_process = Process(target=speedy, args=(traffic_speed_aka,))
traffic_process.start()
traffic_process.join()

for i in traffic_speed_aka:
    print(i.value)

traffic_speed = {}
traffic_speed['US'] = traffic_speed_aka[1].value
traffic_speed['SOUTHAMERICA'] = traffic_speed_aka[2].value
traffic_speed['Europe'] = traffic_speed_aka[3].value
traffic_speed['ASIA'] = traffic_speed_aka[4].value
traffic_speed['AFRICA'] = traffic_speed_aka[5].value
traffic_speed['AUSTRALIA'] = traffic_speed_aka[6].value


perc = 0


#if __name__ == '__main__':



images_cropped = manager.Value(c_bool, 0)
allimages_process = Process(target=allimages, args=(images_cropped,))
allimages_process.start()


# frame per second rate

fps = 30

# video streams call first video stramer, instance of video streamer functoin, link as firs parameter, and name as second

nasa_video_streamer = video_streamer("https://www.youtube.com/watch?v=RtU_mdL2vBM", 'nasa_stream.bin')
#coral_video_streamer = video_streamer("https://www.youtube.com/watch?v=j841CHAewLo", 'coral_stream.bin')
aquarium_video_streamer = video_streamer("https://www.youtube.com/watch?v=4W-PjCkFYXo&feature=youtu.be", 'aquarium_stream.bin' )


# nasa_process = Process(target=nasa_video_streamer.streamBin, args=())
# nasa_process.start()
#
# aquarium_process = Process(target=aquarium_video_streamer.streamBin, args=())
# aquarium_process.start()

thread.start_new_thread(nasa_video_streamer.streamBin, ())
thread.start_new_thread(aquarium_video_streamer.streamBin, ())

nasa_video_framer = video_framer(nasa_video_streamer.filename)
#coral_video_framer = video_framer(coral_video_streamer.filename)
aquarium_video_framer = video_framer(aquarium_video_streamer.filename)

# main loads main rendering operations, creates matrix etc. has to be at the beginning
def captureScreen(file_):

    glPixelStorei(GL_PACK_ALIGNMENT, 1)
    data = glReadPixels(0, 0, width_screen, height_screen, GL_RGBA, GL_UNSIGNED_BYTE)
    image = Image.frombytes("RGBA", (width_screen, height_screen), data)
    image = image.transpose(Image.FLIP_TOP_BOTTOM)
    image.save(file_, 'png')


def main():
    #display = Display(size=(1920, 1080))
    #display.start()
    pygame.init()  # pygame function which initializes the process
    #frame = 0
    width = width_screen
    height = height_screen
    pygame.display.set_mode((width, height), DOUBLEBUF | OPENGL | FULLSCREEN)  # size of screen, mode of screen
    glEnable(GL_POLYGON_SMOOTH) # to make images less pixelized
    glMatrixMode(GL_MODELVIEW)  # treat each element individually
    glPixelStorei(GL_UNPACK_ALIGNMENT, 1)
    glLoadIdentity()  # loads identity matrix, which tells it it's at 0,0,0
    gluPerspective(1, width / height, 0.0,
                   100)  # gives matrix perspective. tells it where the screen is in that space https://www.opengl.org/sdk/docs/man2/xhtml/gluPerspective.xml

    glTranslatef(0, 0, -50)  # camera goes back to see everything smaller -50
    glScalef(0.15, 0.15, 0)  # scales the perspective down, of the whole camera view
main()

# ImageClass load all the images inside, self is the image class, gets replaced when calling the function with e.g. background_image etc., image class is an object, assigns then e.g. width to background_image etc.

class imageClass(object):
    def __init__(self, path):
        self.path = path
        self.image = pygame.image.load(self.path)
        self.textureData = pygame.image.tostring(self.image, "RGB", 2)
        self.width = self.image.get_width()
        self.height = self.image.get_height()
    def updateImage(self, images_cropped):
        if(images_cropped==1):
            try:
                self.image = pygame.image.load(self.path)
                self.textureData = pygame.image.tostring(self.image, "RGB", 1)
            except:
                print('a')



# Load Images

background_image = imageClass('background_tile_map.bmp')
satellites1_image = imageClass('images/satellites1_screenshot.bmp')
satellites2_image = imageClass('images/satellites2_screenshot.bmp')
#boat_image = imageClass('images/boat_screenshot.bmp')
image_internet_traffic = imageClass('images/imageinternettraffic.bmp')
image_cables = imageClass('images/cables_screenshot.bmp')
#cable_north = imageClass('cables/US/cable_626.bmp')
#cable_center = imageClass('cables/ASIA/cable_628.bmp')
#cable_south = imageClass('cables/AUSTRALIA/cable_646.bmp')


cables = conti()
cables_north = {}
cables_north['US'] = cables['US']
cables_north['Europe'] = cables['Europe']
cables_north['ASIA'] = cables['ASIA']



cables_center = {}
cables_center['ASIA'] = cables['ASIA']
cables_center['AFRICA'] = cables['AFRICA']
cables_center['SOUTHAMERICA'] = cables['SOUTHAMERICA']

cables_south = {}
cables_south['AUSTRALIA'] = cables['AUSTRALIA']
cables_south['AFRICA'] = cables['AFRICA']
cables_south['SOUTHAMERICA'] = cables['SOUTHAMERICA']

north_factor = 0
center_factor = 0
south_factor = 0

key = random.choice(cables_south.keys())
cable_south = imageClass(random.choice(cables_south[key]))
south_factor = traffic_speed[key]

key = random.choice(cables_north.keys())
cable_north = imageClass(random.choice(cables_north[key]))
north_factor = traffic_speed[key]

key = random.choice(cables_center.keys())
cable_center = imageClass(random.choice(cables_center[key]))
center_factor = traffic_speed[key]

# change put inside video texture, and put it into superwall

texture_id = glGenTextures(11)

translate_cable_north = 0
translate_cable_center = 0
translate_cable_south = 0
# for speed of images and videos
translate_nasa = 0
nasa_lane = -6
translate_fishy_video = 0
fishy_video_lane = 0
translate_map = 0

translate_boat = 0
#boat_lane = 8
translate_satellites1 = 0
satellites1_lane = -8
translate_satellites2 = 0
satellites2_lane = 0
translate_aquarium = 0
aquarium_lane = 13.5
translate_image_internet_traffic = 0
traffic_lane = 0
translate_cables = 0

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

frame_index = 0
# LOOP FOR IMAGES & VIDEOS
speedofbackground = traffic_speed_aka[0].value * 0.0001
while True:
    #captureScreen('frames1/frame%s.png' % frame_index)
    frame_index += 1
    #print(speedy(1))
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
    superwall(background_image.textureData, background_image.width, background_image.height, 0, -1, 3)  # first background main
    superwall(background_image.textureData, background_image.width, background_image.height, -8, -1, 3)  # this is for the background image to be able to move, 2nd image next to main one
    glPopMatrix()

    # nasa_video_framer

    glPushMatrix()
    glTranslatef(translate_nasa, 0, 0)
    glScalef(0.25, 0.25, 0)
    if(time.time()>=nasa_video_framer.old_time+(1./fps)):      #call video framer that took time, time now is bigger than old time, if it's biger or equal, old time + 1 / frames per second aka 30. each frame to be rendered 1 second divided by 30. add to old time. if now if bigger than last we rendered the frame,
        nasa_video_framer.old_time = time.time()               # last time frame is getting rendered
        try:
            video_texture_player(nasa_video_framer.get_video_frame(), -6, nasa_lane, 0)    # give frame, gets from nasa vidoe framer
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
    glScalef(0.19, 0.19, 0)
    if(time.time()>=aquarium_video_framer.old_time+(1./fps)):
        aquarium_video_framer.old_time = time.time()
        try:
            video_texture_player(aquarium_video_framer.get_video_frame(), 11, 10, 0)
        except Exception as ex:
            print(ex.message)
    glPopMatrix()

    # satellites 1 POSITION OKAY the one with the whole globe

    glPushMatrix()
    glTranslatef(translate_satellites1, 0, 0)
    glScalef(0.22, 0.22, 0)
    satellites1_image.updateImage(images_cropped.value)
    superwall(satellites1_image.textureData, satellites1_image.width, satellites1_image.height, 25, satellites1_lane, 4)
    glPopMatrix()

    # satellites 2

    glPushMatrix()
    glTranslatef(translate_satellites2, 0, 0)
    glScalef(0.17, 0.2, 0)
    satellites2_image.updateImage(images_cropped.value)
    superwall(satellites2_image.textureData, satellites2_image.width, satellites2_image.height, 25, satellites2_lane, 5) # 2 is trexture id any number from 0 to 3
    glPopMatrix()

    # boat_image POSITION OKAY

    #glPushMatrix()
    #glTranslatef(translate_boat, 0, 0)
    #glScalef(0.23, 0.18, 0)
    #boat_image.updateImage(images_cropped.value)
    #superwall(boat_image.textureData, boat_image.width, boat_image.height, 10, boat_lane, 6)
    #glPopMatrix()

    # image_internet_traffic

    # glPushMatrix()
    # glTranslatef(translate_image_internet_traffic, 0, 0)
    # glScalef(0.15, 0.15, 0)
    # image_internet_traffic.updateImage(images_cropped.value)
    # superwall(image_internet_traffic.textureData, image_internet_traffic.width, image_internet_traffic.height, 25, traffic_lane, 7)
    # glPopMatrix()

    glPushMatrix()
    glTranslate(translate_cable_north, 0, 0)
    glScale(0.15, 0.15, 0)
    superwall(cable_north.textureData, cable_north.width, cable_north.height, 25, 13, 8)
    glPopMatrix()

    glPushMatrix()
    glTranslate(translate_cable_center, 0, 0)
    glScale(0.15, 0.15, 0)
    superwall(cable_center.textureData, cable_center.width, cable_center.height, 25, 2, 9)
    glPopMatrix()

    glPushMatrix()
    glTranslate(translate_cable_south, 0, 0)
    glScale(0.15, 0.15, 0)
    superwall(cable_south.textureData, cable_south.width, cable_south.height, 25, -9, 10)
    glPopMatrix()
    # image_cables

    glPushMatrix()
    glTranslatef(translate_cables, 0, 0)
    glScalef(0.2, 0.3, 0)
    image_cables.updateImage(images_cropped.value)
    #superwall(image_cables.textureData, image_cables.width, image_cables.height, 2, 2, 2)
    glPopMatrix()

    # SPEEEEED

    # Background speed

    if (translate_map <= +8):  # -8 is when camera jumps back and movement starts again
        translate_map += speedofbackground   # uses number from speed scraper
    else:
        translate_map = 0

    # translate_aquarium

    if(translate_aquarium>=-15):
        translate_aquarium-= 0.0013*0
    else:
        translate_aquarium=0
        if (aquarium_lane <= -8):
            aquarium_lane = 8
        else:
            aquarium_lane -= 8

    # translate_satellites1

    if(translate_satellites1>=-30):
        translate_satellites1-= 0.010
    else:
        translate_satellites1=0
        if(satellites1_lane <= -8):
            satellites1_lane = 8
        else:
            satellites1_lane -= 8

    # translate_satellites2

    if(translate_satellites2>=-15):
        translate_satellites2-= 0.016
    else:
        translate_satellites2=0
        if(satellites2_lane <=  -8):
            satellites2_lane = 8
        else:
            satellites2_lane -= 8

    # translate_boat


    #if(translate_boat>=-13):
       # translate_boat-= 0.006
    #else:
     #   translate_boat=0
      #  if(boat_lane <= -8):
       #     boat_lane = 8
        #else:
         #   boat_lane -= 8

    if(translate_cable_north>=-13):
        translate_cable_north -= 0.006 * north_factor
    else:
        key = random.choice(cables_north.keys())
        cable_north = imageClass(random.choice(cables_north[key]))
        translate_cable_north = 0
        north_factor = traffic_speed[key]

    if (translate_cable_center >= -13):
        translate_cable_center -= 0.006 * center_factor
    else:
        key = random.choice(cables_center.keys())
        cable_center = imageClass(random.choice(cables_center[key]))
        translate_cable_center = 0
        center_factor = traffic_speed[key]

    if (translate_cable_south >= -13):
        translate_cable_south -= 0.006 * south_factor
    else:
        key = random.choice(cables_south.keys())
        cable_south = imageClass(random.choice(cables_south[key]))
        translate_cable_south = 0
        south_factor = traffic_speed[key]


    # translate_image_internet_traffic

    if(translate_image_internet_traffic>=-40):
        translate_image_internet_traffic-= 0.025
    else:
        translate_image_internet_traffic=0
        if (traffic_lane <= -8):
            traffic_lane = 8
        else:
            traffic_lane -= 8

    # translate_cables

    if(translate_nasa>=-50):
        translate_nasa-= 0.003*0
    else:
        translate_nasa=0
        if (nasa_lane <= -6):
            nasa_lane = 6
        else:
            nasa_lane -= 6

# THE END

    pygame.display.flip()
