from PIL import Image, ImageOps, ImageEnhance
from PyQt5.QtCore import*
from PyQt5.QtWidgets import*
from PyQt5.QtGui import*
import os

app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle('пiпр')

workdir = ''
def chooseWorkdir():
    global workdir
    workdir = QFileDialog.getExistingDirectory()
def filter():
    global workdir
    extensions  = ('png', 'rgb', 'jpg', 'bmp', 'svg')
    
    files = os.listdir(workdir)
    print(files)
    kfs = []
    for fil in files:
        if fil.endswith(extensions):
            kfs.append(fil)
    return kfs
def showFilenamelist(kfs):
    global workdir
    chooseWorkdir()
    kfs = filter()
    papki_list.addItems(kfs)

pic = ''
def create_img():
    global pic
    pic = ImageProcessor(papki_list.selectedItems()[0].text())
    pic.showImage(os.path.join(workdir,papki_list.selectedItems()[0].text()))


class ImageProcessor():
    def __init__(self, filename):
        self.filename = None
        self.image = None
        self.dir = None
        self.save_dir = "Modified/"
        self.original_image = None
    def load_copy_image(self,filename):
        self.filename = filename
        fullmane = os.path.join(workdir, filename)
        self.image = image.open(fullmane)
        self.original_image = self.image.copy()
    def resetImage(self):
        self.image = self.original_image.copy()
        self.showImage(os.path.join(workdir, self.filename))
    def loadImage(self, filename):
        self.filename = papki_list.selectedItems()[0].text()
        file_path = os.path.join(workdir, filename)
        self.showImage(file_path)
    def showImage(self, path):
        kartinka.hide()
        pixmapimage = QPixmap (path)
        w, h = kartinka.width(), kartinka.height()
        pixmapimage = pixmapimage.scaled (w, h, Qt. KeepAspectRatio)
        kartinka.setPixmap (pixmapimage)
        kartinka.show()
    def to_nigers(self):
        gray = ImageOps.grayscale()
        self.changed.append(gray)
        gray.save('gray.jpg')





    def saveImage(self):
        path = os.path.join(workdir, self.save_dir)
        if not(os.path.exists(path) or os.path.isdir (path)):
            os.mkdir(path)
        image_path = os.path.join(path, self.filename)
        self.image.save(image_path)



papki = QPushButton("папка")
papki_list = QListWidget()
kartinka = QLabel('kkkkkkkkkkkkkkkk')
left_k = QPushButton('влево')
right_k = QPushButton('вправо')
ZZZ_k = QPushButton('Зеркало')
REZAT_k = QPushButton('Резкость')
sad_k = QPushButton('Ч/Б')
save_k = QPushButton("сохранить")
davai_po_novoi = QPushButton('сбросить фильтры')



kar = ImageProcessor('filename')
sad_k.clicked.connect(kar.to_nigers)


papki_list.itemClicked.connect(create_img)

papki.clicked.connect(showFilenamelist)






layout_main = QHBoxLayout()
kartinki_layout = QVBoxLayout()
file_layout = QVBoxLayout()
knopki_layout = QHBoxLayout()



layout_main.addLayout(file_layout)
layout_main.addLayout(kartinki_layout)
kartinki_layout.addWidget(kartinka)
kartinki_layout.addLayout(knopki_layout)
 
 
file_layout.addWidget(papki)
file_layout.addWidget(papki_list)
knopki_layout.addWidget(left_k)
knopki_layout.addWidget(right_k)
knopki_layout.addWidget(ZZZ_k)
knopki_layout.addWidget(REZAT_k)
knopki_layout.addWidget(sad_k)
knopki_layout.addWidget(save_k)
knopki_layout.addWidget(davai_po_novoi)



main_win.setLayout(layout_main)
main_win.show()
app.exec_()