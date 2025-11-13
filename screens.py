import datetime
from datetime import date
import sqlite3
from kivy.uix.screenmanager import Screen,ScreenManager
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from kivy.properties import StringProperty
from kivy.uix.button import Button
from kivy.uix.dropdown import DropDown
connection = sqlite3.connect("trains.db")
cursor = connection.cursor()
p =''
t1 = ''
class MyWindow(Screen):

    def opuser(self,login,password):

        if login =='':
            popup = Popup(title='Ошибка входа',
                          content=Label(text="Введите логин"),
                          size_hint=(None, None), size=(400, 200))
            popup.open()
        elif password == '':
            popup = Popup(title='Ошибка входа',
                          content=Label(text="Введите пароль"),
                          size_hint=(None, None), size=(400, 200))
            popup.open()
        else:
            statement = f"SELECT id from user WHERE login='{login}' AND password = '{password}' and admin = 0;"
            cursor.execute(statement)
            if not cursor.fetchone():
                st2 =f"SELECT id from user WHERE login='{login}' AND password = '{password}' and admin = 1;"
                cursor.execute(st2)
                if not cursor.fetchone():
                    popup = Popup(title='Ошибка входа',
                                  content=Label(text="Неверные логин или пароль"),
                                  size_hint=(None, None), size=(400, 200))
                    popup.open()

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
        self.manager.current = "user"

    def openAdmin(self):
        self.manager.current = "admin"

    def registr(self):
        self.manager.current = "Registration"

class regi(Screen):


    def exit(self):
        self.manager.current = "login"
    def regis(self,name,fam,otch,login,email,password,password2):

        if name == '' or fam == '' or otch =='' or login =='' or password =='' or password2 == '' or email =='':
            popup = Popup(title='Ошибка регистрации',
                          content=Label(text="Заполните все поля"),
                          size_hint=(None, None), size=(400, 200))
            popup.open()
        elif password != password2:
            popup = Popup(title='Ошибка регистрации',
                          content=Label(text="Пароль не подствержден"),
                          size_hint=(None, None), size=(400, 200))
            popup.open()
        else:
            cursor.execute("INSERT INTO user(login,password,email,name,fam,otch) values(?,?,?,?,?,?)",(login,password,email,name,fam,otch))
            '''self.loginpage =MyWindow()
            self.hide()
            self.loginpage.show()'''
            self.manager.current = "login"
            popup = Popup(title='Успешная регистрация',
                          content=Label(text="Регистрация прошла успешна.Вы можете войти под своим логином в систему"),
                          size_hint=(None, None), size=(400, 200))
            popup.open()
            #self.loginpage.ui.lineEdit.setText(login)
            #self.loginpage.ui.lineEdit_3.setText(password)

class user(Screen):

    def show_bilet(self, in1, in2, in_d):
        # Очистка списка перед началом работы
        self.ids.trip_list.text = ''

        if in1 == '':
            popup = Popup(title='Ошибка поиска',
                          content=Label(text="Не указан город отправки"),
                          size_hint=(None, None), size=(400, 200))
            popup.open()
        elif in2 == '':
            popup = Popup(title='Ошибка поиска',
                          content=Label(text="Не указан город прибытия"),
                          size_hint=(None, None), size=(400, 200))
            popup.open()
        else:
            # Запрос данных из базы
            cursor.execute(f"""SELECT trip.id, start_place, end_place, start_data, start_time, 
                                       end_data, end_time, price, train.model 
                                FROM trip 
                                INNER JOIN train ON trip.train_id = train.id 
                                WHERE trip.start_place LIKE '{in1}%' 
                                  AND trip.end_place LIKE '{in2}%' 
                                  AND start_data = '{in_d}'""")
            result = cursor.fetchall()

            # Проверка результата
            if not result:
                popup = Popup(title='Ошибка поиска',
                              content=Label(text="Нет подходящих данных"),
                              size_hint=(None, None), size=(400, 200))
                popup.open()
            else:
                # Формирование списка рейсов
                for item in result:
                    self.ids.trip_list.text += f'''Рейс: {item[0]} 
    {item[8]}
      {item[1]} ({item[3]}, {item[4]}) -----> {item[2]} ({item[5]}, {item[6]})
                                                 Цена: {item[7]} рублей \n\n'''



    def exit(self):
        self.manager.current = "login"

    def show_trip(self, t):
        t1 = t

        self.manager.current = "trip"
        #self.lab_text = t


        #s = self.ui.listWidget.currentItem().text().split('\n')

       # id =s[0].split(':')[1]
        #cursor.execute(f"SELECT van,number FROM seat where trip_id = {id} and busy = 0")
        #result = cursor.fetchall()
        #for item in result:
            #self.trip.ui.listWidget.addItem(f'''Вагон:{item[0]} Место:{item[1]}''')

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


class Trip(Screen):
    lab_text = StringProperty()

    def exit(self):
        self.manager.current = "user"

    def bron(self):
        if self.ui.listWidget.currentItem() is None:
            popup = Popup(title='Ошибка брони',
                          content=Label(text="Выберите место"),
                          size_hint=(None, None), size=(400, 200))
            popup.open()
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

class Cab(Screen):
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

class Admin(Screen):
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
        self.ui.listWidget.itemDoubleClicked.connect(self.show_trip)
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


class r_admin(Screen):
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

class Analiz(Screen):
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
        self.ui.label_14.setText(result[-1])
        cursor.execute("SELECT start_time  FROM trip GROUP BY start_time ORDER BY COUNT(*) desc")
        result = cursor.fetchone()
        self.ui.label_16.setText(result[-1])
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


class Trip_admin(Screen):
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

class Analiz_one(Screen):
    def __init__(self):
        super().__init__()
        self.ui = Ui_St_one()
        self.ui.setupUi(self)
        current_date = datetime.datetime.now()
        self.ui.dateEdit.setDate(current_date.date())
        self.ui.dateEdit_2.setDate(current_date.date())
        self.ui.pushButton.clicked.connect(self.search)
        self.ui.pushButton_2.clicked.connect(self.exit)

    def exit(self):
        self.win = Admin()
        self.hide()
        self.win.show()

    def search(self):
        start = str(self.ui.dateEdit.date().toString('yyyy-MM-dd'))
        end = str(self.ui.dateEdit_2.date().toString('yyyy-MM-dd'))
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
            self.ui.label_8.setText(str(result[0]))
            cursor.execute(f"select train.model from trip inner join train where trip.start_data >='{start}' and trip.start_data <='{end}' group by (train.model) order by count(trip.id) desc limit 1 ")
            result = cursor.fetchone()
            self.ui.label_10.setText(str(result[0]))
            cursor.execute(f"select count(seat.id) from seat  inner join trip  where seat.busy = 1 and trip.start_data >='{start}' and trip.start_data <='{end}'")
            seat = cursor.fetchone()
            cursor.execute(f"select count(id) from trip  where trip.start_data >='{start}' and trip.start_data <='{end}'")
            trip = cursor.fetchone()
            res = round(int(seat[0]) / int(trip[0]), 1)
            self.ui.label_12.setText(str(res))
            cursor.execute(f"SELECT start_data  FROM trip  where trip.start_data >='{start}' and trip.start_data <='{end}' GROUP BY start_data ORDER BY COUNT(*) desc")
            result = cursor.fetchone()
            self.ui.label_14.setText(result[-1])
            cursor.execute(f"SELECT start_time  FROM trip  where trip.start_data >='{start}' and trip.start_data <='{end}' GROUP BY start_time ORDER BY COUNT(*) desc")
            result = cursor.fetchone()
            self.ui.label_16.setText(result[-1])



connection.commit()
#connection.close()
