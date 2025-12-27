from tkinter import *
from PIL import Image, ImageTk
root = Tk()
root.title('Image')
root.geometry('400 x 400')
upload = Image.open('images.png')
image = ImageTk.PhotoImage(upload)
lable = Label(root, image = image, height = 350 , width= 300)
lable.place(x=50 , y=0)
lable2 = Label(root, text="This is how the Image is Placed")
lable2.place(x=40 , y=360)
root.mainloop()
