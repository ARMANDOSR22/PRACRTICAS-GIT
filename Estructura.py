# -*- coding: utf-8 -*-
"""
Created on Thu Jan 29 08:10:27 2026

@author: josea
"""


import cv2 
img=cv2.imread("IMG3.jpg")

cv2.imshow("Imagen", img)
cv2.waitKey(0)
cv2.destroyAllWindows()