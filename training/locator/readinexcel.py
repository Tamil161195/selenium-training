import xlrd

path = r'C:\Users\UDHAYA NILA.S\Desktop\selenium_training\student.xlsx'

excel_workbook = xlrd.open_workbook(path)
print(excel_workbook)

worksheet = excel_workbook.sheet_by_name('personal_data')
print(worksheet)

rows = worksheet.get_rows()
print(rows)

#for ele in rows:
   # print(ele)


#for ele in rows:
    #print(ele[0], ele[1], ele[2], ele[3])

for ele in rows:
    print(ele[0].value, ele[1].value, ele[2].value, ele[3].value)