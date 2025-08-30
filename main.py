from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import smtplib
import os
from dotenv import load_dotenv


def main():
    load_dotenv()
    time ="2 года"
    successful = ['API','GitHub','Основы Python','Web разработка',]
    pocessed = ['Python введение','Введение javascript','Знакомствот с Django','Верстка для питониста']
    email = "arseniy123.b@yandex.ru"
    email_password = os.getenv("EMAIL_PASSWORD")
    server = smtplib.SMTP_SSL('smtp.yandex.ru:465')
    msg = MIMEMultipart()

    msg["From"] = "arseniy123.b@yandex.ru"
    msg["To"] = "arseniy123.b@yandex.ru"
    msg["Subject"] = "Тестовое письмо "

    if successful:
        message=f"Привет Мама(Папа), я занимаюсь в школе третье место уже {time}. В процессе я выполнил модули: {successful}! Сейчас я работаю над модулями {pocessed}. Обучение мне нравится,я получил море знаний!"
    else:
        message=f"Привет Мама(Папа), я занимаюсь в школе третье место уже {time}. Сейчас я работаю над модулями {processed}. Пока что я улучшаю свои навыки и узнаю много нового!"

    msg.attach(MIMEText(message, "plain"))
    password = email_password 
    server.login(email, password)
    server.sendmail(msg["From"],msg["To"],msg.as_string())


if __name__ == '__main__':
    main()