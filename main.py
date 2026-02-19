from loguru import logger
import csv
import os
from PyQt5.QtWidgets import QApplication, QMainWindow, QHBoxLayout, QSlider, QVBoxLayout, QLabel, QMessageBox
from PyQt5 import QtWidgets, QtCore, Qt
from PyQt5.QtCore import Qt
import sys
logger.remove()


class Window(QMainWindow):
    def __init__(self):
        super(Window, self).__init__()

        self.task_manager = TaskManager()

        self.setWindowTitle("Task Manager")
        self.resize(800, 400)
        self.layout = QHBoxLayout()
        self.centralwidget = QtWidgets.QWidget(self)
        self.centralwidget.setObjectName("centralwidget")
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(0, 220, 201, 81))
        self.pushButton.setObjectName("добавить задачу")
        self.pushButton.setText("Добавить задачу")
        self.pushButton.clicked.connect(self.addt)
        self.layout.addWidget(self.pushButton)

        self.pushButton1 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton1.setGeometry(QtCore.QRect(200, 220, 201, 81))
        self.pushButton1.setObjectName("просмотреть задачи")
        self.pushButton1.setText("Просмотреть задачи")
        self.pushButton1.clicked.connect(self.showt)
        self.layout.addWidget(self.pushButton1)

        self.pushButton2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton2.setGeometry(QtCore.QRect(400, 220, 201, 81))
        self.pushButton2.setObjectName("завершение задачи")
        self.pushButton2.setText('Отметка задачу как завершенную')
        self.pushButton2.clicked.connect(self.finisht)
        self.layout.addWidget(self.pushButton2)

        self.pushButton3 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton3.setGeometry(QtCore.QRect(600, 220, 201, 81))
        self.pushButton3.setObjectName("выйти")
        self.pushButton3.setText('Выйти')
        self.pushButton3.clicked.connect(self.exitt)
        self.layout.addWidget(self.pushButton3)

        self.setCentralWidget(self.centralwidget)
        self.setLayout(self.layout)
        self.show()


    def addt(self):

        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(30, 20, 150, 200))
        self.lineEdit.setObjectName("название")
        self.lineEdit.setPlaceholderText("Введите название")
        self.lineEdit.adjustSize()
        self.lineEdit.show()

        self.lineEdit1 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit1.setGeometry(QtCore.QRect(30, 40, 150, 200))
        self.lineEdit1.setObjectName("описание")
        self.lineEdit1.setPlaceholderText("Введите описание")
        self.lineEdit1.adjustSize()
        self.lineEdit1.show()

        self.sld = QSlider(Qt.Horizontal, self)
        self.sld.setGeometry(30, 80, 200, 20)
        self.sld.setRange(1, 5)
        self.sld.show()
        self.sld.valueChanged[int].connect(self.changeValue)

        self.lbl = QLabel("Важность задачи: ", self)
        self.lbl.setGeometry(80, 90, 200, 20)
        self.lbl.show()

        self.pushButton4 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton4.setGeometry(QtCore.QRect(30, 120, 150, 81))
        self.pushButton4.setObjectName("сохранить")
        self.pushButton4.setText('Сохранить задачу')
        self.pushButton4.clicked.connect(self.savet)
        self.pushButton4.show()

    def showt(self):
        text = self.task_manager.list_tasks()
        msg = QMessageBox()
        msg.setText(f"{text}")
        msg.setIcon(QMessageBox.Information)
        msg.setStandardButtons(QMessageBox.Ok)
        msg.setWindowTitle("Tasks")
        a = msg.exec_()

    def finisht(self):
        self.lineEdit2 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit2.setGeometry(QtCore.QRect(430, 40, 150, 200))
        self.lineEdit2.setObjectName("завершение")
        self.lineEdit2.setPlaceholderText("Введите название")
        self.lineEdit2.adjustSize()
        self.lineEdit2.show()

        self.pushButton5 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton5.setGeometry(QtCore.QRect(430, 120, 150, 81))
        self.pushButton5.setObjectName("завершение задачи")
        self.pushButton5.setText('Отметить завершенной')
        self.pushButton5.clicked.connect(self.finishtask)
        self.pushButton5.show()

    def finishtask(self):
        text = self.lineEdit2.text()
        if text != "":
            self.task_manager.mark_task_as_done(text)
            msg = QMessageBox()
            msg.setText(f"Задача {text} отмечена как завершенная")
            msg.setIcon(QMessageBox.Information)
            msg.setStandardButtons(QMessageBox.Ok)
            a = msg.exec_()
        else:
            warn = QMessageBox()
            warn.setText("Вы не заполнили поле ввода данных")
            warn.setIcon(QMessageBox.Warning)
            warn.setStandardButtons(QMessageBox.Ok | QMessageBox.Cancel)
            a = warn.exec_()

    def exitt(self):
        self.deleteLater()

    def savet(self):
        text = self.lineEdit.text()
        text1 = self.lineEdit1.text()
        sldval = self.sld.value()
        if text != "" and text1 != "" and sldval in range(1, 6):
            task = Task(text, text1, sldval)
            self.task_manager.add_task(task)
            msg = QMessageBox()
            msg.setText("Задача успешно добавлена")
            msg.setIcon(QMessageBox.Information)
            msg.setStandardButtons(QMessageBox.Ok)
            a = msg.exec_()
        else:
            warn = QMessageBox()
            warn.setText("Вы не заполнили поля ввода данных")
            warn.setIcon(QMessageBox.Warning)
            warn.setStandardButtons(QMessageBox.Ok | QMessageBox.Cancel)
            a = warn.exec_()
        self.sld.deleteLater()
        self.lineEdit.deleteLater()
        self.lineEdit1.deleteLater()
        self.lbl.deleteLater()
        self.pushButton4.deleteLater()



    def changeValue(self, value):
        self.lbl.setText(f"Важность задачи: {value}")
        self.update()



class Task:
    def __init__(self, title, description, importance=1, status="Новая"):
        self.title = title
        self.description = description
        self.importance = importance
        self.status = status

    def mark_as_done(self):
        self.status = "Завершена"

class TaskManager:
    def __init__(self, tasks_file="tasks.csv"):
        self.tasks_file = tasks_file
        self.tasks = []
        self.completed_tasks = []
        self.load_tasks()

    def load_tasks(self):
        if os.path.exists(self.tasks_file):
            with open(self.tasks_file, mode='r', newline='') as file:
                reader = csv.DictReader(file, delimiter=";")
                for row in reader:
                    task = Task(
                        row['Title'],
                        row['Description'],
                        int(row['Importance']),
                        row['Status']
                    )
                    if task.status == "Завершена":
                        self.completed_tasks.append(task)
                    else:
                        self.tasks.append(task)

    def save_tasks(self):
        with open(self.tasks_file, mode='w', newline='') as file:
            writer = csv.writer(file, delimiter=";")
            writer.writerow(["Title", "Description", "Importance", "Status"])
            for task in self.tasks:
                writer.writerow([task.title, task.description, task.importance, task.status])
            for task in self.completed_tasks:
                writer.writerow([task.title, task.description, task.importance, task.status])

    def add_task(self, task):
        self.tasks.append(task)
        self.save_tasks()
        message = f"Добавлена новая задача: {task.title}"
        logger.success(message)
        print(message)

    def list_tasks(self):
        message = "Список активных задач (отсортированных по важности):\n"
        print(message)
        logger.info("Начинается сортировка задач")
        sorted_tasks = sorted(self.tasks, key=lambda task: task.importance)
        for task in sorted_tasks:
            if task.status != "Завершена":
                message += f"Заголовок: {task.title}, Описание: {task.description}, Важность: {task.importance}, Статус: {task.status}\n"
                print(message)

        if self.completed_tasks:
            msg = "Список завершенных задач:"
            print(msg)
            for task in self.completed_tasks:
                message += f"Заголовок: {task.title}, Описание: {task.description}, Важность: {task.importance}, Статус: {task.status}\n"
                print(message)
        return message

    def mark_task_as_done(self, title):
        titlelist = [task.title for task in self.tasks]
        if title not in titlelist:
            message = f"Задача с заголовком '{title}' не найдена."
            logger.warning(message)
            print(message)
            return
        for task in self.tasks:
            if task.status != "Завершена":
                task.mark_as_done()
                self.completed_tasks.append(task)
                self.save_tasks()
                message = f"Задача '{title}' отмечена как завершенная."
                logger.success(message)
                print(message)
                return
            else:
                print(f"задача {task.title} уже завершена")


def main():
    log_file = "task_manager.log"
    logger.add(log_file)

    task_manager = TaskManager()

    while True:
        print("1. Добавить задачу")
        print("2. Просмотреть задачи")
        print("3. Отметить задачу как завершенную")
        print("4. Выйти")
        choice = input("Выберите действие: ")

        if choice == '1':
            title = input("Введите заголовок задачи: ")
            description = input("Введите описание задачи: ")
            try:
                importance = int(input("Введите индекс важности (1-5): "))
            except ValueError:
                print("Вы ввели текст, а не число")
                continue
            if 1 <= importance <= 5:
                task = Task(title, description, importance)
                task_manager.add_task(task)
            else:
                print("Неверный индекс важности. Индекс должен быть в диапазоне от 1 до 5.")
                logger.warning(f"Пользователь ввёл неожидаемый индекс - {importance}")
        elif choice == '2':
            task_manager.list_tasks()
        elif choice == '3':
            title = input("Введите заголовок задачи, которую хотите отметить как завершенную: ")
            task_manager.mark_task_as_done(title)
        elif choice == '4':
            break
        else:
            print("Неверный выбор. Пожалуйста, выберите действие снова.")
            logger.warning("Пользователь ввёл неожидаемый вариант")
        print()


if __name__ == "__main__":
    # main()
    import sys

    app = QtWidgets.QApplication(sys.argv)
    window = Window()
    window.show()
    sys.exit(app.exec_())
