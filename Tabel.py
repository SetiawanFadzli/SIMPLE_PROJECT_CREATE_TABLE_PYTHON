import sys
from PyQt5.QtWidgets import QMainWindow
from PyQt5.QtWidgets import QApplication
from PyQt5.QtWidgets import QMessageBox
from PyQt5.QtWidgets import QTableWidgetItem
from PyQt5.uic import loadUi
import pymysql


class Tabel(QMainWindow):
    def __init__(self):
        QMainWindow.__init__(self)
        loadUi('form_tabel.ui',self)
        self.setWindowTitle('Create Table in Database')
        self.btnBuatTabel.clicked.connect(self.buatTabel)
        self.btnHapusTabel.clicked.connect(self.hapusTabel)

    def tampilPesan(self,pesan):
        msgbox=QMessageBox()
        msgbox.setIcon(QMessageBox.Information)
        msgbox.setWindowTitle('Python GUI & MySQL')
        msgbox.setText(pesan)
        msgbox.exec()

    def tampilTabel(self):
        #koneksi mysql
        conn=pymysql.connect(host="localhost",user="root",password="",database="perpustakaan_db")

        #menampilkan daftar tabel
        query="SHOW TABLES"
        cursor=conn.cursor()
        cursor.execute(query)
        data_tabel=cursor.fetchall()

        #tutuo koneksi
        conn.close()

        #tampilkan daftar database pada tabel
        n_tabel=len(data_tabel)
        self.tabelDatabase.setRowCount(n_tabel)
        baris=0
        for x in data_tabel:
            self.tabelDatabase.setItem(baris, 0, QTableWidgetItem(x[0]))
            baris=baris+1

    def buatTabel(self):
        #membuat koneksi
        conn=pymysql.connect(host="localhost",user="root",password="",database="perpustakaan_db")

        #buat tabel
        query="CREATE TABLE tbl_buku (isbn VARCHAR(15), judul VARCHAR(50),pengarang VARCHAR(30),penerbit VARCHAR(20), tahun INT, kategori VARCHAR(20), jumlah INT, PRIMARY KEY(isbn))"
        cursor=conn.cursor()
        cursor.execute(query)

        #tutup koneksi
        conn.close()

        #tampilkan pesan
        self.tampilPesan("Tabel telah berhasil dibuat")

        #tampilkan daftar tabel
        self.tampilTabel()

    def hapusTabel(self):
        #koneksi
        conn=pymysql.connect(host="localhost",user="root",password="",database="perpustakaan_db")

        #hapus tabel
        query="DROP TABLE tbl_buku"
        cursor=conn.cursor()
        cursor.execute(query)

        #tutup koneksi
        conn.close()

        #tampilkan pesan
        self.tampilPesan("Tabel berhasli dihapus")

        #tampilkan daftar tabel
        self.tampilTabel()

if __name__=="__main__":
    app=QApplication(sys.argv)
    form=Tabel()
    form.show()
    sys.exit(app.exec_())
        
