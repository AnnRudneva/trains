import sqlite3
connection = sqlite3.connect("trains.db")
cursor = connection.cursor()

cursor.execute('''Create table if not exists user (
id integer  primary key autoincrement,
login text not null unique,
password text not null unique,
email  text unique,
admin integer default 0,
name text,
fam text,
otch text)
''')

cursor.execute('''create table if not exists train(
id integer  primary key autoincrement,
model text,
van_number integer not null)''')

cursor.execute('''create table if not exists seat(
id integer  primary key autoincrement,
van integer not null,
raw integer not null,
number integer not null,
busy integer default 0,
trip_id integer,
constraint seat_train_fk foreign key(trip_id) references trip(id))''')

cursor.execute('''create table if not exists trip(
id integer  primary key autoincrement,
company text,
start_place text,
end_place text,
price integer not null,
animals integer default 0,
start_data text,
end_data text,
start_time text
end_time text,
train_id integer,
constraint train_trip_fk foreign key(train_id ) references train(id))
''')

cursor.execute('''create table if not exists bron(
id integer primary key autoincrement,
user_id integer,
seat_id integer,
constraint user_bron_fk foreign key(user_id) references user(id),
constraint seat_bron_id foreign key(seat_id) references seat(id))
''')

#cursor.execute("insert into trip(start_place,end_place,price,start_data,start_time,end_data,end_time,train_id) values(?,?,?,?,?,?,?,?)",('Москва,Казанский вокзал','Казань,Казань -2',3000,'2024-11-30','12:00:00:00','2024-11-30','23:00:00',3))
#cursor.execute("update trip set end_time = '22:00:00:00',start_time = '20:00:00:00' where id = 21")





connection.commit()
connection.close()


