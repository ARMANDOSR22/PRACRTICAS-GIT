# -*- coding: utf-8 -*-
"""
Created on Thu Jan 22 07:36:08 2026

@author: josea
"""
from tkinter import messagebox
import cv2
import easygui as ventana
extension = ["*.jpg","*.png","*.gif"]
imagen  = ventana.fileopenbox(msg="Abrir archivo ",
                               title="Buscador de imagenes",
                               default="",
                               filetypes=extension)#es para seleccionar y mostrar la imagen que yo quiera 
print(imagen[len(imagen)-3:])
ext= imagen[len(imagen)-3:]
if ext in ["jpg","png","gif"]:
    print("correcto")
    #img = cv2.imread("img2.jpg")
    #print(img)
    img= cv2.imread(imagen)
    alto,ancho,_= img.shape#para sacar cuantos pixeles es la imagen de cuanto por ancho por alto 
    print(alto,ancho)
    copia=img.copy()
    copia= cv2.resize(copia,(0,0),fx=0.5,fy=0.5)#que lo escale a 0.5 este es para modificar la imagen 
    alto2,ancho2,_=copia.shape
    print(alto2,ancho2)
    cv2.imwrite("copia.jpg", copia)#para crear las imagenes y se guardan en la misma carpeta con el nombre de la copia 
    #cv2.namedWindow("Imagencopia",cv2.WINDOW_NORMAL)#este sirve para poder agrandar y hacer mas chica la imgaen se adapte 
    cv2.imshow("Imagencopia", copia)#este es para mostrar la imagen  y poner nombre a la ventana 
    #cv2.namedWindow("Imagen",cv2.WINDOW_NORMAL)#este sirve para poder agrandar y hacer mas chica la imgaen se adapte 
    cv2.imshow("Imagen", img)#este es para mostrar la imagen  y poner nombre a la ventana 
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print ("Error")
    messagebox.showinfo("Error","imagen incorrecta")
    