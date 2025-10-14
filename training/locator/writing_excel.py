from openpyxl import Workbook

workbook = Workbook()

worksheet = workbook.active


worksheet.title = 'personal_data'


worksheet['A1'] = 'name'
worksheet['B1'] = 'place'
worksheet['C1'] = 'phone_num'
worksheet['D1'] = 'email_id'

data_list = [
     ['Shreekar', 'Mumbai', '9080706050', 'shreekar@gmail.com'],
     ['Thrithu', 'Chennai', '9181716151', 'thrithu@gmail.com'],
     ['Sai Kiran', 'Bengaluru', '9283746566', 'kiran@gmail.com'],
     ['Sai Nagesh', 'Delhi', '8090767890', 'nagesh@gmail.com']
 ]

for data in data_list:
     worksheet.append(data)

workbook.save("student.xlsx")
