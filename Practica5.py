# -*- coding: utf-8 -*-
"""
Created on Thu Jan 29 07:28:35 2026

@author: josea
"""


import cv2 
img=cv2.imread("IMG3.jpg")
roi=cv2.selectROI("ROI",img)
nuevaimagen=img[int(roi[1]):int(roi[1]+roi[3]),int(roi[0]):int(roi[0]+roi[2])]

alto,ancho,_=nuevaimagen.shape
nuevaimagen=cv2.resize(nuevaimagen, (ancho,alto))
cv2.imwrite("recorte.jpg", nuevaimagen)
recorte=cv2.imread("recorte.jpg")
cv2.imshow("recorte", recorte)
R,G,B=cv2.split(recorte)

while(True):
    if cv2.waitKey(1) & 0xFF == ord('a'):
        print("presionaste la tecla A")
        cv2.imshow("R",R)
    if cv2.waitKey(1) & 0xFF == ord('s'):
        print("presionaste la tecla S")
        cv2.imshow("G",G)
    if cv2.waitKey(1) & 0xFF == ord('d'):
        print("presionaste la tecla D")
        cv2.imshow("B",B)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Salir")
        break
              
#cv2.imwrite(filename, img)

cv2.namedWindow("Imagen",cv2.WINDOW_NORMAL)

cv2.imshow("Imagen", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
