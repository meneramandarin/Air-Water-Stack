from os import walk, listdir


def conti():
    dirlist = listdir('cables')
    con_cables = []
    cable_dic = {}

    for dir in dirlist:
        f = []
        for (_, _,filenames) in walk('cables/' + dir):
            f.extend('cables/'+dir+'/'+file for file in filenames)

        j = (dir, f)
        con_cables.append(j)

    return dict(con_cables)

