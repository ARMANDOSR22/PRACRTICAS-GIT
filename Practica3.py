# -*- coding: utf-8 -*-
"""
Created on Fri Jan 23 10:24:37 2026

@author: josea
"""


import cv2 
img=cv2.imread("IMG3.jpg")
img2=img.copy()#la copia de mi imagen
img2=cv2.cvtColor(img2,cv2.COLOR_BGR2GRAY)#ESCALA DE GRISES
cv2.imwrite("Gris.jpg", img2)
img2=cv2.imread("Gris.jpg")
#cv2.namedWindow("Gris",cv2.WINDOW_NORMAL)
#cv2.imshow("Gris", img2)
#concatenamos las matrices vertical y horixzontal 
dosimagenes=cv2.vconcat([img,img2])
cv2.namedWindow("Imagen",cv2.WINDOW_NORMAL)
cv2.imshow("Imagen", dosimagenes)
cv2.waitKey(0)
cv2.destroyAllWindows()
