#学生成绩管理系统数据库版
from pymysql import Connection

#获取到MySQL数据库的链接对象
conn = Connection(
    host = 'localhost',
    port = 3306,
    user = 'root',
    password = '***',
    autocommit = True
)

#获取游标对象
cursor = conn.cursor()
#创建数据库
cursor.execute("create database if not exists student_management charset utf8")
conn.select_db("student_management")
cursor.execute("create table if not exists student(id int primary key auto_increment, name varchar(20),score int);")

#获取所有学生信息
def get_all_students():
    cursor.execute("select * from student")
    results = cursor.fetchall()
    return results

#菜单功能
def show_menu():
    print("----------学生成绩管理系统----------\n1.添加学生\n2.查询学生\n3.显示全部学生\n4.删除学生\n5.退出系统")
    return int(input("请输入你的选择："))

#添加学生
def add_student():
    name = input("请输入学生姓名：")
    score = int(input("请输入学生成绩："))
    sql = f"insert into student (name, score)" \
          f"values('{name}', {score})"
    cursor.execute(sql)

#查询学生
def search_student():
    results = get_all_students()
    found = False
    name = input("请输入查询学生姓名：")
    for i in results:
        if i[1] == name:
            found = True
            print("id：%d\n学生姓名：%s\n成绩：%d"%(i[0],i[1],i[2]))
    if found == False:
            print("没有找到该学生")

#显示全部学生
def show_all():
    results = get_all_students()
    if len(results) == 0:
        print("暂无学生信息")
        return
    for i in results:
        print("id：%d\n学生姓名：%s\n成绩：%d"%(i[0],i[1],i[2]))

#删除学生
def delete_student():
    results = get_all_students()
    found = False
    id = int(input("请输入要删除的学生id："))
    sql = f"delete from student where id = {id}"
    for i in results:
        if i[0] == id:
            found = True
            break
    if found == True:
        cursor.execute(sql)
    else:
        print("没有找到该学生")

#主程序循环
while True:
    a = show_menu()
    if a == 1:
        add_student()
    elif a == 2:
        search_student()
    elif a == 3:
        show_all()
    elif a == 4:
        delete_student()
    elif a == 5:
        print("系统退出")
        conn.close()
        break