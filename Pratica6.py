# -*- coding: utf-8 -*-
"""
Created on Thu Jan 29 08:09:23 2026

@author: josea
"""


import cv2 
img=cv2.imread("IMG3.jpg")
img1=cv2.imread("supreme.png")

alto,ancho,_= img.shape
alto1,ancho1,_= img1.shape
if(alto+ancho)>(alto1+ancho1):
    img=cv2.resize(img, (ancho1,alto1))
else:
    img1=cv2.resize(img1,(ancho,alto))
    
alpha=0.5# influencia de la primera imagen
beta= 0.9# peso de influencia de la segunda imagen
gamma=80# valor de compensación
resultado = cv2. addWeighted(img,alpha,img1,beta,gamma)
cv2.imwrite("resultado.jpg",resultado)
resultado=cv2.imread("resultado.jpg")
cv2.imshow("resultado",resultado)

    
cv2.imshow("Imagen", img)
cv2.imshow("Imagen1", img1)
cv2.waitKey(0)
cv2.destroyAllWindows()