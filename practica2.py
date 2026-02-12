# -*- coding: utf-8 -*-
"""
Created on Thu Jan 22 09:38:26 2026

@author: josea
"""

import cv2 
img=cv2.imread("IMG3.jpg")
copia= img.copy()





img2=cv2.cvtColor(copia, cv2.COLOR_BGR2HSV)
H,S,V= cv2.split(img2)
cv2.namedWindow("H",cv2.WINDOW_NORMAL)
cv2.imshow("H", H)
cv2.namedWindow("S",cv2.WINDOW_NORMAL)
cv2.imshow("S", S)
cv2.namedWindow("V",cv2.WINDOW_NORMAL)
cv2.imshow("V", V)
R,G,B = cv2.split(img)#cada una va a tener la capa de pixeles 
cv2.namedWindow("R",cv2.WINDOW_NORMAL)
cv2.imshow("R", R)
cv2.namedWindow("G",cv2.WINDOW_NORMAL)
cv2.imshow("G", G)
cv2.namedWindow("B",cv2.WINDOW_NORMAL)
cv2.imshow("B", B)
cv2.namedWindow("imagen",cv2.WINDOW_NORMAL)
cv2.imshow("Imagen", img)


cv2.imwrite("copiaH.jpg", H)#para crear las imagenes y se guardan en la misma carpeta con el nombre de la copia 
cv2.imwrite("copiaS.jpg", S)#para crear las imagenes y se guardan en la misma carpeta con el nombre de la copia 
cv2.imwrite("copiaV.jpg", V)#para crear las imagenes y se guardan en la misma carpeta con el nombre de la copia 
cv2.imwrite("copiaR.jpg", R)#para crear las imagenes y se guardan en la misma carpeta con el nombre de la copia 
cv2.imwrite("copiaG.jpg", G)#para crear las imagenes y se guardan en la misma carpeta con el nombre de la copia 
cv2.imwrite("copiaB.jpg", B)#para crear las imagenes y se guardan en la misma carpeta con el nombre de la copia 
#cv2.namedWindow("Imagencopia",cv2.WINDOW_NORMAL)#este sirve para poder agrandar y hacer mas chica la imgaen se adapte 
#cv2.imshow("Imagencopia", copia)#este es para mostrar la imagen  y poner nombre a la ventana 




cv2.waitKey(0)
cv2.destroyAllWindows()



