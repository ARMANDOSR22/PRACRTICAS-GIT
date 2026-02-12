# -*- coding: utf-8 -*-
"""
Created on Thu Feb  5 07:27:43 2026

@author: josea
"""
#azul
#azul claro : 100,100,20
#ãzul oscuro :125,255,255

import cv2
import numpy as np
img = cv2.imread("primarios.jpeg")
hsv = cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
verde1 = np.array([25,20,20])
verde2 = np.array([100,255,255])
azul1 = np.array([100,100,20])
azul2 = np.array([125,255,255])
verde1 = np.array([25,20,20])


rojo= np.array([100,100,20])
rojo1c= np.array([5,255,255])
rojo2= np.array([175,100,20])
rojo2c= np.array([ 179,255,255])
kernel  = np.ones((7,7),np.uint8)
#mascara azul
mascarazul = cv2.inRange(hsv, azul1, azul2)
#mascara verde
mascaraverde = cv2.inRange(hsv, verde1, verde2)
#union de mascaras
mascara=cv2.add(mascaraverde, mascarazul)
#mophologia de mascaras
mascara = cv2.morphologyEx(mascara, cv2.MORPH_CLOSE, kernel)
mascara = cv2.morphologyEx(mascara, cv2.MORPH_OPEN, kernel)
resultado = cv2.bitwise_and(img, img, mask=mascara)



resultado[mascara>0]=(0,0,255)#i encuentra el color lo cambia por el otro 

alpha=0.9# influencia de la primera imagen
beta= 0.9# peso de influencia de la segunda imagen
gamma=0# valor de compensación
union = cv2. addWeighted(img,alpha,resultado,beta,gamma)#unia las imagenes 
cv2.imshow("Conta",union)
cv2.imshow('Mascara', resultado)
cv2.imshow("Imagen", img)
cv2.waitKey(0)
cv2.destroyAllWindows()