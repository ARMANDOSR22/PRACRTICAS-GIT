# -*- coding: utf-8 -*-
"""
Created on Fri Jan 23 10:42:56 2026

@author: josea
"""


import cv2 
img=cv2.imread("IMG3.jpg")

parte = img[0:193,0:]#[horizontalizq:verticalder  horizontarizq:horizontalDer]
parte2 = img[193:,0:]


parte3 = img[0:,0:341]#[horizontalizq:verticalder  horizontarizq:horizontalDer]
parte4 = img[0:,341:]

ancho,alto,_= img.shape
div= alto/2
div2=ancho/2
#copia= cv2.resize(parte,(ancho,alto))
#copia2= cv2.resize(parte2,(ancho,alto))
dosimagenes=cv2.vconcat([parte,img,parte2])
dosimagenes2=cv2.hconcat([parte3,img,parte4])

cv2.imwrite("parte.jpg",parte)
parte = cv2.imread("parte.jpg")


'''
cv2.imwrite("parte2.jpg",parte2)
parte2 = cv2.imread("parte2.jpg")

#cv2.namedWindow("Parte2",cv2.WINDOW_NORMAL)
cv2.imshow("Parte2", parte2)

#cv2.namedWindow("Parte",cv2.WINDOW_NORMAL)
cv2.imshow("Parte", parte)


#cv2.namedWindow("Imagen",cv2.WINDOW_NORMAL)

'''

cv2.namedWindow("Imagen",cv2.WINDOW_NORMAL)
cv2.imshow("Imagen", img)
cv2.imshow("concat",dosimagenes)
cv2.imshow("concat2",dosimagenes2)
print (parte)
print (ancho,alto)
print (div2,div)
cv2.waitKey(0)
cv2.destroyAllWindows()



