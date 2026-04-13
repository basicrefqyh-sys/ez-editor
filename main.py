from PyQt5.QtWidgets import*
import os
from PyQt5.QtGui import QPixmap
from PIL import Image
from PyQt5.QtCore import Qt
from PIL import ImageFilter
from PIL.ImageFilter import*
workdir = ''

app = QApplication([])
win = QWidget()
btn_fold = QPushButton('Folder')
lis = QListWidget()
btn1 = QPushButton('Left')
btn2 = QPushButton('Right')
btn3 = QPushButton('Mirror')
btn4 = QPushButton('Sharpness')
btn5 = QPushButton('B&W')
label = QLabel('Image')
win.resize(700, 400)
row_h = QHBoxLayout()
row_v = QVBoxLayout()
row_h.addWidget(btn1)
row_h.addWidget(btn2)
row_h.addWidget(btn3)
row_h.addWidget(btn4)
row_h.addWidget(btn5)
row_v.addWidget(btn_fold)
row_v.addWidget(lis)
new_v = QVBoxLayout()
new_v.addWidget(label)
new_v.addLayout(row_h)
new_h = QHBoxLayout()
new_h.addLayout(row_v)
new_h.addLayout(new_v)
win.setLayout(new_h)
def filter(files, extensions):
    result = []
    for filename in files:
        for ext in extensions:
            if filename.endswith(ext):
                result.append(filename)
    return result

def chooseWorkdir():
    global workdir
    workdir = QFileDialog.getExistingDirectory()

def showFilesnamesList():
    extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp']
    chooseWorkdir()
    filenames = filter(os.listdir(workdir), extensions)
    lis.clear()
    for filename in filenames:
        lis.addItem(filename)

class ImageProcessor():
    def __init__(self):
        self.image = None
        self.dir = None
        self.filename = None
        self.save_dir = "Modified/"

    def do_bw(self):
        self.image = self.image.convert('L')
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)

    def do_mirror(self):
        self.image = self.image.transpose(Image.FLIP_LEFT_RIGHT)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)

    def do_sharp(self):
        self.image = self.image.filter(SHARPEN)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)

    def do_right(self):
        self.image = self.image.transpose(Image.ROTATE_270)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)

    def do_left(self):
        self.image = self.image.transpose(Image.ROTATE_90)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)

    def loadImage(self, dir, filename):
        "when loading, remember the path and file name"
        self.dir = dir
        self.filename = filename
        image_path = os.path.join(dir,filename)
        self.image = Image.open(image_path)

    def showImage(self, path):
        label.hide()
        pixmapimage = QPixmap(path)
        w,h = label.width(), label.height()
        pixmapimage = pixmapimage.scaled(w,h, Qt.KeepAspectRatio)
        label.setPixmap(pixmapimage)
        label.show()

    def saveImage(self):
        path = os.path.join(workdir, self.save_dir)
        if not(os.path.exists(path) or os.path.isdir(path)):
            os.mkdir(path)
        fullname = os.path.join(path, self.filename)
        self.image.save(fullname)

workimage = ImageProcessor()
def showChosenImage():
    if lis.currentRow() >= 0:
        filename = lis.currentItem().text()
        workimage.loadImage(workdir,filename)
        image_path = os.path.join(workimage.dir, workimage.filename)
        workimage.showImage(image_path)
btn_fold.clicked.connect(showFilesnamesList)
btn1.clicked.connect(workimage.do_left)
btn2.clicked.connect(workimage.do_right)
btn3.clicked.connect(workimage.do_mirror)
btn4.clicked.connect(workimage.do_sharp)
btn5.clicked.connect(workimage.do_bw)
lis.currentRowChanged.connect(showChosenImage)
win.show()
app.exec()