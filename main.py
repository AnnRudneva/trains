import datetime
from datetime import date
from PyQt6.QtWidgets import QApplication,QMainWindow,QDialog,QMessageBox,QWidget
import sqlite3
from login import Ui_Dialog
from userpage import Ui_userpage
from adminpage import Ui_adminpage
from registration import Ui_RDialog
from trippage import Ui_TWindow
from regastration_admin import Ui_reg_admin
from stat_all import Ui_St_all
from trippage_admin import Ui_Trip_admin
from stat_one import Ui_St_one
from cabinet import Ui_MainWindow_cab


connection = sqlite3.connect("trains.db")
cursor = connection.cursor()
p =''
class MyWindow(QDialog):
    def __init__(self):
        super().__init__()

        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        self.ui.pushButton.clicked.connect(self.opuser)
        self.ui.pushButton_2.clicked.connect(self.registr)

    def opuser(self):
        login = self.ui.lineEdit.text()
        password = self.ui.lineEdit_3.text()
        if login =='':
            msg = QMessageBox.information(
                self,
                'Ошибка входа',
                'Введите логин!',
            )
        elif password == '':
            msg = QMessageBox.information(
                self,
                'Ошибка входа',
                'Введите пароль!')
        else:
            statement = f"SELECT id from user WHERE login='{login}' AND password = '{password}' and admin = 0;"
            cursor.execute(statement)
            if not cursor.fetchone():
                st2 =f"SELECT id from user WHERE login='{login}' AND password = '{password}' and admin = 1;"
                cursor.execute(st2)
                if not cursor.fetchone():
                    msg = QMessageBox.information(
                        self,
                        'Ошибка входа',
                        'Неверно введены логин или пароль!' )
                    self.ui.lineEdit.setText('')
                    self.ui.lineEdit_3.setText('')
                else:
                    self.openAdmin()
            else:
                '''statement = f"SELECT id from user WHERE login='{login}' AND password = '{password}' and admin = 0;"
                cursor.execute(statement)
                self.user_id =int(cursor.fetchone())
                print(self.user_id)'''
                self.login = login
                self.openMainWindow()


    def openMainWindow(self):
        self.userpage = user()
        self.hide()
        self.userpage.show()

    def openAdmin(self):
        self.adminpage = Admin()
        self.hide()
        self.adminpage.show()

    def registr(self):
        self.registrationpage = regi()
        self.hide()
        self.registrationpage.show()

class regi(QDialog):
    def __init__(self):
        super().__init__()

        self.ui = Ui_RDialog()
        self.ui.setupUi(self)

        self.ui.pushButton.clicked.connect(self.registrasia)
        self.ui.pushButton_2.clicked.connect(self.exit)

    def exit(self):
        self.win = MyWindow()
        self.hide()
        self.win.show()
    def registrasia(self):
        name=self.ui.lineEdit.text()
        fam=self.ui.lineEdit_2.text()
        otch=self.ui.lineEdit_3.text()
        login=self.ui.lineEdit_4.text()
        password=self.ui.lineEdit_5.text()
        password2=self.ui.lineEdit_6.text()
        email=self.ui.lineEdit_7.text()
        if name == '' or fam == '' or otch =='' or login =='' or password =='' or password2 == '' or email =='':
            msg = QMessageBox.information(
                self,
                'Ошибка регистрации',
                'Пожалуйста,заполните все поля!')
        elif password != password2:
            msg = QMessageBox.information(
                self,
                'Ошибка регистрации',
                'Пароль не подтвержден!')
        elif  "@."not in email :
            msg = QMessageBox.information(
                self,
                'Ошибка регистрации',
                'Почта введена не верно!')

        else:
            cursor.execute("INSERT INTO user(login,password,email,name,fam,otch) values(?,?,?,?,?,?)",(login,password,email,name,fam,otch))
            self.loginpage =MyWindow()
            self.hide()
            self.loginpage.show()
            msg = QMessageBox.information(
                self,
                'Успешная регисирация',
                'Вы успешно зарегистрированны!Теперь Вы можете зайти в систему под своим логином.')
            self.loginpage.ui.lineEdit.setText(login)
            self.loginpage.ui.lineEdit_3.setText(password)

class user(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_userpage()
        self.ui.setupUi(self)
        current_date = datetime.datetime.now()
        self.ui.lineEdit_3.setText(str(current_date.date()))
        self.ui.pushButton.clicked.connect(self.show_bilet)
        self.ui.pushButton_exit.clicked.connect(self.exit)
        self.ui.listWidget.itemDoubleClicked.connect( lambda: self.show_trip())
        self.ui.pushButton_2.clicked.connect(lambda :self.show_cab())

    def show_bilet(self):
        self.ui.listWidget.clear()
        if self.ui.lineEdit.text() == '':
            msg = QMessageBox.information(
                self,
                'Ошибка поиска',
                'Не указан город отправки!')
        elif self.ui.lineEdit_2 =='':
            msg = QMessageBox.information(
                self,
                'Ошибка поиска',
                'Не указан город прибытия')
        else:
            statr_pl= self.ui.lineEdit.text()
            end_pl = self.ui.lineEdit_2.text()
            start_d = self.ui.lineEdit_3.text()
            print(start_d)
            '''cursor.execute("Select start_data from trip")
            r = cursor.fetchall()
            print(r)'''
            cursor.execute(f"SELECT trip.id,start_place,end_place,start_data,start_time,end_data,end_time,price,train.model FROM trip inner join train on trip.train_id = train.id where trip.start_place  like '{statr_pl}%' and trip.end_place like '{end_pl}%' and start_data = '{start_d}' ")
            result = cursor.fetchall()
            if result == []:
                msg = QMessageBox.information(
                    self,
                    'Ошибка поиска',
                    'Нет подходящих рейсов!')
                self.ui.lineEdit.setText('')
                self.ui.lineEdit_2.setText('')

            else:
                for item in result:
                    self.ui.listWidget.addItem(f'''Рейс:{item[0]} 
{item[8]}
    {item[1]} ({item[3]},{item[4]}) -----> {item[2]} ({item[5]},{item[6]}) 
                                               Цена:{item[7]} рублей 
    ''')


    def exit(self):
        self.vxod =MyWindow()
        self.hide()
        self.vxod.show()

    def show_trip(self):
        self.trip = Trip()
        self.trip.ui.label_2.setText(self.ui.listWidget.currentItem().text())
        s = self.ui.listWidget.currentItem().text().split('\n')
        id =s[0].split(':')[1]
        cursor.execute(f"SELECT van,number FROM seat where trip_id = {id} and busy = 0")
        result = cursor.fetchall()
        for item in result:
            self.trip.ui.listWidget.addItem(f'''Вагон:{item[0]} Место:{item[1]}''')
        self.hide()
        self.trip.show()
    def show_cab(self):
        self.cab = Cab()
        p = 'ruda'
        print(p)
        cursor.execute(f"SELECT login,password,email,name,fam,otch,id FROM user WHERE login = '{p}'")

        res = cursor.fetchall()
        print(res)
        print(res[0][0])
        self.cab.ui.lineEdit_login.setText(res[0][0])
        self.cab.ui.lineEdit_password.setText(res[0][1])
        self.cab.ui.lineEdit_email.setText(res[0][2])
        self.cab.ui.lineEdit_name.setText(res[0][3])
        self.cab.ui.lineEdit_surname.setText(res[0][4])
        self.cab.ui.lineEdit_6.setText(res[0][5])
        self.cab.id = res[0][6]
        print(self.cab.id)

        self.hide()
        self.cab.show()

class Cab(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow_cab()
        self.ui.setupUi(self)
        self.id =0
        self.ui.pushButton.clicked.connect(self.change)
        self.ui.pushButton_2.clicked.connect(self.exit)

    def change(self):
        login = self.ui.lineEdit_login.text()
        password =self.ui.lineEdit_password.text()
        email = self.ui.lineEdit_email.text()
        name = self.ui.lineEdit_name.text()
        surname = self.ui.lineEdit_surname.text()
        otch = self.ui.lineEdit_6.text()
        cursor.execute(f"update user set login = '{login}',password = '{password}',email = '{email}',name = '{name}',fam = '{surname}',otch ='{otch}' where id ={self.id} ")
        msg =  QMessageBox.information(self,'Успешное изменение','Информация успешно изменена!')

    def exit(self):
        self.main = user()
        self.hide()
        self.main.show()

class Trip(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_TWindow()
        self.ui.setupUi(self)
        self.ui.pushButton.clicked.connect(self.bron)
        self.ui.pushButton_2.clicked.connect(self.exit)


    def exit(self):
        self.win = user()
        self.hide()
        self.win.show()
    def bron(self):
        if self.ui.listWidget.currentItem() is None:
            msg = QMessageBox.information(
                self,
                'Ошибка бронирования',
                'Выберите место!')
        else:
            s = self.ui.label_2.text().split('\n')
            trip_id = int(s[0].split(':')[1])
            st = self.ui.listWidget.currentItem().text().split(' ')
            van = int(st[0].split(':')[1])
            seat = int(st[1].split(':')[1])
            password = self.ui.lineEdit.text()
            if password == '':
                msg = QMessageBox.information(
                    self,
                    'Ошибка подтверждения',
                    'Подтвердите пароль!')
            else:
                st2 = f"SELECT id from user  where password = '{password}' and admin = 0"
                cursor.execute(st2)
                user_id = cursor.fetchone()
                if user_id == None:
                    msg = QMessageBox.information(
                        self,
                        'Ошибка подтверждения',
                        'Неверно введен пароль!')
                    self.ui.lineEdit.setText('')
                else:
                    cursor.execute(
                        f"UPDATE seat SET busy = 1 WHERE trip_id ={trip_id} AND van ={van} AND number ={seat}")
                    cursor.execute(f"SELECT id FROM seat  WHERE trip_id ={trip_id} AND van ={van} AND number ={seat}")
                    id = cursor.fetchone()
                    cursor.execute("INSERT INTO bron(user_id,seat_id) values(?,?) ", (int(user_id[0]), int(id[0])))
                    self.ui.listWidget.takeItem(self.ui.listWidget.currentRow())
                    msg = QMessageBox.information(
                        self,
                        'Успешная бронь',
                        'Место забронировано!')


class Admin(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_adminpage()
        self.ui.setupUi(self)
        cur_d = date.today()
        cursor.execute(
            f"SELECT trip.id,start_place,end_place,start_data,start_time,end_data,end_time,price,train.model ,count(seat.id ) FROM trip inner join train on trip.train_id = train.id inner join seat on trip.id = seat.trip_id  where trip.start_data >= '{cur_d}' and seat.busy = 0 group by trip.id order by trip.start_data")
        result = cursor.fetchall()

        for item in result:
            self.ui.listWidget.addItem(f'''Рейс:{item[0]} 
        {item[8]}
            {item[1]} ({item[3]},{item[4]}) -----> {item[2]} ({item[5]},{item[6]}) 
                                                       Цена:{item[7]} рублей 
                Свободные места: {item[9]}
            ''')
        self.ui.pushButton_3.clicked.connect(self.registr)
        self.ui.pushButton.clicked.connect(self.stat_all)
        #self.ui.listWidget.itemDoubleClicked.connect(self.show_trip)
        self.ui.pushButton_2.clicked.connect(self.stat_one)
        self.ui.pushButton_4.clicked.connect(self.exit)

    def exit(self):
        self.win = MyWindow()
        self.hide()
        self.win.show()
    def registr(self):
        self.registr_page = r_admin()
        self.hide()
        self.registr_page.show()

    def stat_all(self):
        self.stat_all = Analiz()
        self.hide()
        self.stat_all.show()

    def show_trip(self):
        self.trip = Trip_admin()
        self.trip.ui.label_2.setText(self.ui.listWidget.currentItem().text())
        s = self.ui.listWidget.currentItem().text().split('\n')
        id =s[0].split(':')[1]
        cursor.execute(f"SELECT van,number FROM seat where trip_id = {id} and busy = 0")
        result = cursor.fetchall()
        for item in result:
            self.trip.ui.listWidget.addItem(f'''Вагон:{item[0]} Место:{item[1]}''')
        cursor.execute(f"SELECT van,number FROM seat where trip_id = {id} and busy = 1")
        result = cursor.fetchall()
        for item in result:
            self.trip.ui.listWidget_2.addItem(f'''Вагон:{item[0]} Место:{item[1]}''')
        self.hide()
        self.trip.show()

    def stat_one(self):
        self.one = Analiz_one()
        self.hide()
        self.one.show()


class r_admin(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_reg_admin()
        self.ui.setupUi(self)
        self.ui.pushButton.clicked.connect(self.reg)
        self.ui.pushButton_2.clicked.connect(self.exit)
    def reg(self):
        name = self.ui.lineEdit.text()
        fam = self.ui.lineEdit_2.text()
        otch = self.ui.lineEdit_3.text()
        login = self.ui.lineEdit_4.text()
        password = self.ui.lineEdit_5.text()
        email = self.ui.lineEdit_7.text()
        if name == '' or fam == '' or otch == '' or login == '' or password == ''   or email == '':
            msg = QMessageBox.information(
                self,
                'Ошибка регистрации',
                'Пожалуйста,заполните все поля!')

        elif  "@."not in email :
            msg = QMessageBox.information(
                self,
                'Ошибка регистрации',
                'Почта введена не верно!')
        else:
            cursor.execute("INSERT INTO user(login,password,email,name,fam,otch) values(?,?,?,?,?,?)",
                           (login, password, email, name, fam, otch))
            msg = QMessageBox.information(
                self,
                'Успешная регисирация',
                'Клиент успешно зарегистрирован!')
            self.ui.lineEdit.clear()
            self.ui.lineEdit_2.clear()
            self.ui.lineEdit_3.clear()
            self.ui.lineEdit_4.clear()
            self.ui.lineEdit_5.clear()
            self.ui.lineEdit_7.clear()

    def exit(self):
        self.main = Admin()
        self.hide()
        self.main.show()

class Analiz(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_St_all()
        self.ui.setupUi(self)
        cursor.execute('''SELECT start_place,end_place, COUNT(*) as count FROM trip GROUP BY start_place,end_place ORDER BY count ;''')
        result = cursor.fetchall()
        f1 = result[-1][0].split(',')
        f2 = result[-1][1].split(',')
        self.ui.label_2.setText(f1[0]+' --- '+f2[0])
        cursor.execute("SELECT start_place,end_place, COUNT(*) FROM trip GROUP BY start_place,end_place ORDER BY COUNT(*)  LIMIT 1")
        result = cursor.fetchone()
        f11 = result[0].split(',')
        f22 = result[1].split(',')
        self.ui.label_6.setText(f11[0] + ' --- ' + f22[0])
        cursor.execute(f"select round(avg(price),2) from trip")
        result = cursor.fetchone()
        self.ui.label_4.setText(str(result[0]))
        cursor.execute(f"select train.model from trip inner join train group by (train.model) order by count(trip.id) limit 1 ")
        result = cursor.fetchone()
        self.ui.label_8.setText(str(result[0]))
        cursor.execute(
            f"select train.model from trip inner join train group by (train.model) order by count(trip.id) desc limit 1 ")
        result = cursor.fetchone()
        self.ui.label_10.setText(str(result[0]))
        cursor.execute(
            f"select count(id) from seat where busy = 1 ")
        seat = cursor.fetchone()
        cursor.execute(
            f"select count(id) from trip ")
        trip = cursor.fetchone()
        res = round(int(seat[0])/int(trip[0]),1)
        self.ui.label_12.setText(str(res))
        cursor.execute("SELECT start_data  FROM trip GROUP BY start_data ORDER BY COUNT(*) desc")
        result = cursor.fetchone()
        #self.ui.label_14.setText(result[-1])
        cursor.execute("SELECT start_time  FROM trip GROUP BY start_time ORDER BY COUNT(*) desc")
        result = cursor.fetchone()
        #self.ui.label_16.setText(result[-1])
        cursor.execute("select count(*) from bron ")
        result = cursor.fetchone()
        self.ui.label_20.setText(str(result[0]))
        cursor.execute("select user_id from bron  group by user_id order by count(*) desc limit 1")
        name = cursor.fetchone()
        cursor.execute("select login,name,fam,otch from user where id = ?", name)
        result = cursor.fetchone()
        self.ui.label_18.setText(str(result[0])+' ('+ result[2 ] + ' '+result[1] +' ' + result[3] +' )')
        self.ui.pushButton.clicked.connect(self.exit)

    def exit(self):
        self.win = Admin()
        self.hide()
        self.win.show()


class Trip_admin(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Trip_admin()
        self.ui.setupUi(self)
        self.ui.pushButton.clicked.connect(self.bron)
        self.ui.pushButton_2.clicked.connect(self.delet)
        self.ui.pushButton_3.clicked.connect(self.exit)

    def exit(self):
        self.win = Admin()
        self.hide()
        self.win.show()

    def bron(self):
        if self.ui.listWidget.currentItem() is None:
            msg = QMessageBox.information(
                self,
                'Ошибка бронирования',
                'Выберите место из таблицы свободных мест!')
        else:
            s = self.ui.label_2.text().split('\n')
            trip_id =int( s[0].split(':')[1])
            st = self.ui.listWidget.currentItem().text().split(' ')
            van = int(st[0].split(':')[1])
            seat =int(st[1].split(':')[1])
            login =self.ui.lineEdit.text()
            if login == ' ':
                msg = QMessageBox.information(
                    self,
                    'Ошибка бронирования',
                    'Введите логин пользователя!')
            else:
                st2 = f"SELECT id from user  where login = '{login}'"
                cursor.execute(st2)
                user_id = cursor.fetchone()
                if user_id == None:
                    msg = QMessageBox.information(
                        self,
                        'Ошибка подтверждения',
                        'Неверно введен логин!')
                    self.ui.lineEdit.setText('')
                else:
                    cursor.execute(f"UPDATE seat SET busy = 1 WHERE trip_id ={trip_id} AND van ={van} AND number ={seat}")
                    cursor.execute(f"SELECT id FROM seat  WHERE trip_id ={trip_id} AND van ={van} AND number ={seat}")
                    id = cursor.fetchone()
                    cursor.execute("INSERT INTO bron(user_id,seat_id) values(?,?) ", (int(user_id[0]),int(id[0]) ))
                    self.ui.listWidget_2.addItem(self.ui.listWidget.currentItem().text())
                    self.ui.listWidget.takeItem(self.ui.listWidget.currentRow())
                    msg = QMessageBox.information(
                        self,
                        'Успешная бронь',
                        'Место забронировано!')
                    self.ui.lineEdit.clear()
    def delet(self):
        print('off')
        if self.ui.listWidget_2.currentItem() is None:
            msg = QMessageBox.information(
                self,
                'Ошибка удаления брони',
                'Выберите место из таблицы занятых мест!')
        else:
            s = self.ui.label_2.text().split('\n')
            trip_id = int(s[0].split(':')[1])
            st = self.ui.listWidget_2.currentItem().text().split(' ')
            van = int(st[0].split(':')[1])
            seat = int(st[1].split(':')[1])
            cursor.execute(f"UPDATE seat SET busy = 0 WHERE trip_id ={trip_id} AND van ={van} AND number ={seat}")
            cursor.execute(f"SELECT id FROM seat  WHERE trip_id ={trip_id} AND van ={van} AND number ={seat}")
            id = cursor.fetchone()
            cursor.execute('delete from bron where id =?', id)
            self.ui.listWidget.addItem(self.ui.listWidget_2.currentItem().text())
            self.ui.listWidget_2.takeItem(self.ui.listWidget_2.currentRow())
            msg = QMessageBox.information(
                self,
                'Успешное удаление',
                'Бронь отменена!')
            self.ui.lineEdit.clear()

class Analiz_one(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_St_one()
        self.ui.setupUi(self)
        current_date = datetime.datetime.now()

        self.ui.pushButton.clicked.connect(self.search)
        self.ui.pushButton_2.clicked.connect(self.exit)

    def exit(self):
        self.win = Admin()
        self.hide()
        self.win.show()

    def search(self):
        start = self.ui.lineEdit.text()
        end = self.ui.lineEdit_2.text()
        if end < start:
            msg = QMessageBox.information(
                self,
                'Ошибка поиска',
                'Убедитесь,что период указан верно!')
        else:
            cursor.execute(f"SELECT start_place,end_place, COUNT(*) as count FROM trip where start_data >='{start}' and start_data <='{end}' GROUP BY start_place,end_place  ORDER BY count ")
            result = cursor.fetchall()
            f1 = result[-1][0].split(',')
            f2 = result[-1][1].split(',')
            self.ui.label_2.setText(f1[0] + ' --- ' + f2[0])
            cursor.execute(f"SELECT start_place,end_place, COUNT(*) FROM trip where start_data >='{start}' and start_data <='{end}' GROUP BY start_place,end_place  ORDER BY COUNT(*)  LIMIT 1")
            result = cursor.fetchone()
            f11 = result[0].split(',')
            f22 = result[1].split(',')
            self.ui.label_6.setText(f11[0] + ' --- ' + f22[0])
            cursor.execute(f"select round(avg(price),2) from trip where start_data >='{start}' and start_data <='{end}'")
            result = cursor.fetchone()
            self.ui.label_4.setText(str(result[0]))
            cursor.execute(f"select train.model from trip inner join train  where trip.start_data >='{start}' and trip.start_data <='{end}' group by (train.model) order by count(trip.id) limit 1 ")
            result = cursor.fetchone()
            #self.ui.label_8.setText(str(result[0]))
            cursor.execute(f"select train.model from trip inner join train where trip.start_data >='{start}' and trip.start_data <='{end}' group by (train.model) order by count(trip.id) desc limit 1 ")
            result = cursor.fetchone()
            #self.ui.label_10.setText(str(result[0]))
            cursor.execute(f"select count(seat.id) from seat  inner join trip  where seat.busy = 1 and trip.start_data >='{start}' and trip.start_data <='{end}'")
            seat = cursor.fetchone()
            cursor.execute(f"select count(id) from trip  where trip.start_data >='{start}' and trip.start_data <='{end}'")
            trip = cursor.fetchone()
            res = round(int(seat[0]) / int(trip[0]), 1)
            self.ui.label_12.setText(str(res))
            cursor.execute(f"SELECT start_data  FROM trip  where trip.start_data >='{start}' and trip.start_data <='{end}' GROUP BY start_data ORDER BY COUNT(*) desc")
            result = cursor.fetchone()
            #self.ui.label_14.setText(result[-1])
            cursor.execute(f"SELECT start_time  FROM trip  where trip.start_data >='{start}' and trip.start_data <='{end}' GROUP BY start_time ORDER BY COUNT(*) desc")
            result = cursor.fetchone()
            #self.ui.label_16.setText(result[-1])
            cursor.execute("select user_id from bron  group by user_id order by count(*) desc limit 1")
            name = cursor.fetchone()
            cursor.execute("select login,name,fam,otch from user where id = ?", name)
            result = cursor.fetchone()
            self.ui.label_18.setText(str(result[0]) + ' (' + result[2] + ' ' + result[1] + ' ' + result[3] + ' )')

if __name__ == '__main__':
    app = QApplication([])
    window = MyWindow()
    registration=regi()
    user_page=user()
    window.show()
    tr_page = Trip()
    admin_page = Admin()
    reg_page = r_admin()
    st_all = Analiz()
    st_one = Analiz_one()
    adm_trip =Trip_admin()
    app.exec()

connection.commit()
connection.close()
