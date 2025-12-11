import requests
from PIL import Image
from StringIO import StringIO

# function to merge images together

def merge_images():

    imagez = []

    result_width = 5*512
    result_height = 3*512

    result = Image.new('RGB', (result_width, result_height))
    i=0
    g=0
    i_exception=-1
    while i<=2:
        j=0
        while j<=4:
            try:
                link = """http://gibs.earthdata.nasa.gov/wmts/epsg4326/best/wmts.cgi?SERVICE=WMTS&REQUEST=GetTile&VERSION=1.0.0&LAYER=MODIS_Terra_CorrectedReflectance_TrueColor&STYLE=&TILEMATRIXSET=250m&TILEMATRIX=2&TILEROW={}&TILECOL={}&FORMAT=image%2Fjpeg&TIME=2017-07-12""".format(i, j)
                imagez.append(Image.open(StringIO(requests.get(link).content)))
                result.paste(im=imagez[g], box=(512*j, 512*i))
                print(g)
                j+=1
                g+=1
            except Exception as e:
                print(e)
                i_exception=i
                print(g)
        if(i_exception==-1):
            i+=1
            print('here')
        else:
            print('or here')
            i_exception=-1
    result.save('background_map.bmp')
    return result

i2 = merge_images()
i2.save('imageinternettraffic.bmp')
